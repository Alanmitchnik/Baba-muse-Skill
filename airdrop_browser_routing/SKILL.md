# Route airdrop browser tasks and verify receipts

## Choose the browser surface first

- Use this skill alongside airdrop-agent. Let airdrop-agent govern tracker columns, status words and the autonomous role. Use only its status words todo, proses, selesai, ditunda, blokir and butuh-aku, and change only columns G, H, J and K.

- Start by naming the surface the task needs before you open any page. State whether the task needs the in-app browser on the phone, the cloud browser, or Chrome on the laptop.

- Use the in-app browser for social task sites that forbid cloud use, including pr.social which never uses cloud. Tell the user to keep the Muse app open on the phone so the in-app browser stays attached.

- For autonomous airdrop runs, follow the airdrop-agent cloud exception. Cloud browser is allowed when the device browser is unavailable, except pr.social and wallet connect steps. Do not start pr.social or a wallet connect in cloud.

- Treat a takeover or handoff link as the cloud browser unless you have evidence it is the laptop browser. Do not start a wallet connect through a takeover link.

- Move a task that needs a wallet extension to the laptop Chrome where that wallet already lives. Ask the user to connect the wallet there and return the public address you see.

- Close unneeded windows and tabs on the laptop before opening a new one. Keep one task in one window until you record its result.

## Handle wallet and verification steps

- Stop at any step that needs a wallet signature, a captcha, a bot check, an OTP or a human tap. Mark that step butuh-aku and give the exact link and the exact action.

- Never ask the user to enter a seed phrase or a private key into a new wallet or a chat. If a site asks for a seed phrase, stop and mark the task blokir with the reason.

- Check that the wallet address on screen matches the public address recorded for that project before you sign or claim. Report a mismatch instead of proceeding.

- For a quest that needs an external link opened and then a Verify tap, use a browser that can hold both tabs. If the phone browser loses the opened link marker, move the Verify step to the laptop instead of retrying the same tap.

## Verify completion before marking done

- Treat a local success screen, a keepsake copy or a confetti animation as not verified. Look for a server receipt, a transaction hash, a points change or a status page that shows the same result.

- Do not use a page reload as proof of failure or success when the site always shows a fresh form after reload. Check the receipt id, the profile page or the points balance instead.

- Record the evidence handle in the tracker proof column before you set a step to selesai. Without that proof, keep the status at proses and write belum terverifikasi in the note.

- When a site reports a simulated or beta verification, write that it was simulated and name what was not tested. Do not present a simulated onchain step as a real transaction.

## Report blockers plainly

- Report each finished step with its proof, each step that needs the user with its link, and each step marked blokir with its reason. Keep the report in chat when the user has moved reports out of other channels.

- When a scheduled run cannot start in the browser its task requires, report that blocker once with the next time you will retry. If the autonomous airdrop task allows cloud under airdrop-agent and is not pr.social or a wallet connect, use cloud instead of reporting an offline blocker. Do not claim the daily work was done.

- When a task fails after the allowed retries, mark it blokir and move to the next task. Do not loop on the same failing tap in the same browser.

## Available connectors

- [Google Sheets](/opt/hatch/connectors/google_sheets/CONNECTOR.md) for reading and updating the tracker status you verify.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Batch the steps that need the user into one short list with links so the user can finish them in one sitting.

- Prefer the official project link from the tracker over a link from a message or a search result when you open a claim page.

- Ask the user to open the Muse app and keep it open before you start an in-app browser run so the run does not fail halfway.
