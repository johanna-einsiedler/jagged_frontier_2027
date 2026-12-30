-- Apple Mail rule: hand every incoming email to notify_one.py,
-- which asks the model on this computer whether the email needs your attention.
--
-- 1. Change the first line below to the folder that holds notify_one.py.
--    Use the full path, starting with /Users/ and your user name.
-- 2. Put the script into Mail's script folder (NOTIFIER.md, section 2, step 4).
-- 3. In Mail: Settings > Rules > Add Rule > Perform the following actions:
--    Run AppleScript > choose mail_rule.
--
-- How it works: Mail hands this script the emails that the rule applies to.
-- For an email that has just arrived, what Mail hands over is often unreadable.
-- The script then looks into the inbox itself, for unread emails of the last two days
-- that it has not handled before. The folder output/seen remembers the handled ones.
--
-- If nothing happens: every run adds lines to  output/mail_rule.log  in that folder.
-- No such file after "Apply Rules": Mail did not run this script.
-- A file  mail_rule_problem.txt  in your home folder: the folder in the first line below is wrong.

property notifierFolder : "/Users/YOURNAME/email-triage-private"
property pythonPath : "/usr/bin/python3"
-- When the script looks into the inbox itself: the name of the one account to look at,
-- as Mail shows it (for example "UniBas"). Leave it empty to look at all accounts.
property onlyAccount : ""

using terms from application "Mail"
	on perform mail action with messages theMessages for rule theRule
		try
			do shell script "test -f " & quoted form of (notifierFolder & "/notify_one.py")
		on error
			try
				do shell script "date '+%Y-%m-%d %H:%M:%S notify_one.py was not found. Check the folder in the first line of mail_rule.' >> \"$HOME/mail_rule_problem.txt\""
			end try
			display notification "notify_one.py was not found. Check the folder in the first line of mail_rule.applescript." with title "Email check is not set up"
			return
		end try
		my trace("Mail ran the rule")
		-- 1. The emails that Mail handed over.
		set notReadable to 0
		repeat with theMessage in theMessages
			if (my handOver(contents of theMessage, false)) is "unreadable" then set notReadable to notReadable + 1
		end repeat
		-- 2. Mail handed over something unreadable: look into the inbox.
		if notReadable > 0 or (count of theMessages) is 0 then
			my trace("Mail handed over an email that cannot be read; looking into the inbox")
			my lookIntoInbox()
		end if
	end perform mail action with messages
end using terms from

-- Reads one email and gives it to notify_one.py.
-- Answers "unreadable", "old" (handled before, skipped) or "new" (given to notify_one.py).
on handOver(theMessage, mustBeNew)
	set theId to ""
	set theSender to ""
	set theSubject to ""
	set theBody to ""
	set theDate to ""
	using terms from application "Mail"
		try
			set theSender to (sender of theMessage) as text
			set theSubject to (subject of theMessage) as text
		on error
			return "unreadable"
		end try
		try
			set theId to (message id of theMessage) as text
		end try
		try
			set theDate to (date received of theMessage) as text
		end try
	end using terms from
	if theId is "" then set theId to theSender & " " & theSubject & " " & theDate
	set firstTime to my markAsHandled(theId)
	if mustBeNew and not firstTime then return "old"
	-- the text of a new email can take a moment to load
	repeat 5 times
		using terms from application "Mail"
			try
				set theBody to (content of theMessage) as text
			end try
		end using terms from
		if theBody is not "" then exit repeat
		do shell script "sleep 2"
	end repeat
	if (length of theBody) > 6000 then set theBody to text 1 thru 6000 of theBody
	my runNotifier(theSender, theSubject, theDate, theBody)
	return "new"
end handOver

-- Starts notify_one.py in the background, so that Mail does not wait for the model.
-- What it prints, error messages too, goes into output/mail_rule.log.
on runNotifier(theSender, theSubject, theDate, theBody)
	try
		set theCommand to quoted form of pythonPath & " " & quoted form of (notifierFolder & "/notify_one.py")
		set theCommand to theCommand & " --sender=" & quoted form of theSender
		set theCommand to theCommand & " --subject=" & quoted form of theSubject
		set theCommand to theCommand & " --date=" & quoted form of theDate
		set theCommand to theCommand & " --body=" & quoted form of theBody
		set theCommand to theCommand & " >> " & quoted form of (notifierFolder & "/output/mail_rule.log") & " 2>&1 &"
		do shell script theCommand
	on error errorText
		my trace("notify_one.py could not be started: " & errorText)
	end try
end runNotifier

-- Looks for unread emails of the last two days in the inbox and hands over those not handled before.
-- A new email can take a moment to appear there, so it looks several times.
on lookIntoInbox()
	set newOnes to 0
	repeat 6 times
		set candidates to {}
		try
			with timeout of 60 seconds
				tell application "Mail"
					set cutoff to (current date) - (2 * days)
					set candidates to (every message of inbox whose read status is false and date received > cutoff)
				end tell
			end timeout
		on error errorText
			my trace("the inbox could not be searched: " & errorText)
			exit repeat
		end try
		if (count of candidates) > 25 then set candidates to items 1 thru 25 of candidates
		repeat with candidate in candidates
			set theCandidate to contents of candidate
			if my isWanted(theCandidate) then
				if (my handOver(theCandidate, true)) is "new" then set newOnes to newOnes + 1
			end if
		end repeat
		if newOnes > 0 then exit repeat
		do shell script "sleep 4"
	end repeat
	my trace("found in the inbox: " & newOnes & " email(s) not handled before")
	if newOnes is 0 and not (my handledLately()) then
		-- nothing found and nothing handled in the last two minutes: say so instead of staying silent
		my runNotifier("", "(a new email that the script could not find in the inbox)", "", "")
	end if
end lookIntoInbox

-- true if the email is in the account named in onlyAccount, or if no account is named
on isWanted(theMessage)
	if onlyAccount is "" then return true
	try
		tell application "Mail" to set accountName to name of account of mailbox of theMessage
		return (accountName is onlyAccount)
	on error
		return true
	end try
end isWanted

-- Remembers an email as handled: one empty folder per email in output/seen.
-- Answers true the first time, false if the email was handled before.
on markAsHandled(theId)
	try
		do shell script "d=" & quoted form of (notifierFolder & "/output/seen") & "; mkdir -p \"$d\" && mkdir \"$d/$(printf %s " & quoted form of theId & " | shasum | cut -c1-40)\""
		return true
	on error
		return false
	end try
end markAsHandled

-- true if an email was marked as handled in the last two minutes; also forgets marks older than two weeks
on handledLately()
	set seenFolder to quoted form of (notifierFolder & "/output/seen")
	try
		do shell script "find " & seenFolder & " -mindepth 1 -maxdepth 1 -type d -mtime +14 -exec rmdir {} + 2>/dev/null; true"
	end try
	try
		do shell script "find " & seenFolder & " -mindepth 1 -maxdepth 1 -type d -mmin -2 | grep -q ."
		return true
	on error
		return false
	end try
end handledLately

-- Adds a line with the time to output/mail_rule.log
on trace(theLine)
	try
		do shell script "mkdir -p " & quoted form of (notifierFolder & "/output") & " && echo \"$(date '+%Y-%m-%d %H:%M:%S')\" " & quoted form of theLine & " >> " & quoted form of (notifierFolder & "/output/mail_rule.log")
	end try
end trace
