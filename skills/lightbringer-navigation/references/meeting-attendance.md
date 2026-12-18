# Meeting agent attendance

Check the connected catalogue for `invite_meeting_agent` and `cancel_meeting_agent_booking`. Availability and permission vary by connection. If unavailable, explain that limitation and point to meeting scheduling in Lightbringer. Do not retry an uncertain booking through another interface.

Work from the user's selected meeting or finite list of meetings. If the user asks for meetings from a calendar, use their authorised calendar connection to identify the matches and obtain the direct join links. Clarify an ambiguous selection, missing link, timezone or intended recording before booking. A calendar read alone does not authorise recording. Preserve an explicit request to attend and record without asking for it again.

For each selected meeting, send its title, direct join URL and explicit `join_mode`. Scheduled mode requires a timezone-qualified `scheduled_for`; report the resolved time to the user. A scheduled time that is too close must not silently become join-now attendance.

Generate one opaque `request_id` per invitation and retain it with the original arguments. An interrupted or uncertain response may have followed a successful booking. Retry unchanged arguments with the same key to recover its receipt; never generate a fresh key just because a response was lost. A changed request is a separate booking and does not cancel the original one.

Report each meeting's returned outcome separately. `pending` and `unknown` are not confirmed bookings. A scheduled receipt confirms scheduling, not admission, recording or a transcript. Do not promise automatic retries, calendar synchronisation, recurring attendance or automatic rescheduling.

Read later status with `fetch` on the returned `meeting_id`; `search` with category `meeting` finds accessible saved meetings. Retain the session identifier, since one meeting can contain several sessions. To cancel, send that meeting and session to `cancel_meeting_agent_booking` only when requested. It cancels pending scheduled attendance, preserves the meeting record and cannot stop a session that already started. If the result is uncertain, repeat the same cancellation or read its status before claiming it was cancelled.
