# Artifact delivery limits

## State the form before the steps

- Say in the first sentence whether the result is a web page inside Muse, a file to download, or something else, and say plainly when it is not a native Android widget, a home screen widget, a phone app, or an installable APK.

- Do not promise a refresh interval, a home screen placement, an offline mode, or a phone notification until you have checked that the form you are delivering supports it.

- Do not give install steps for a device form you have not verified, and do not describe a workaround as the real install.

## Check the claim against the form

- Ask yourself what the user would see after following your steps, and drop any step that would leave them looking for the result in a place where it cannot appear.

- When a screenshot or a reply shows the result is missing from the expected place, stop repeating the same steps and name the mismatch in plain words.

- Offer the closest form that does exist, such as opening the artifact inside Muse or saving a link, and say what it loses compared with what the user asked for.

## Recover after a wrong promise

- Correct the earlier claim in the next reply, name what the deliverable actually is, and remove any install steps that no longer apply.

- Give one usable next move in the form that exists, and ask the user whether that form is acceptable before adding more steps.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user which device form matters most before you build, so you can choose a form that fits instead of adapting one that does not.

- When the user needs a native widget or app, say so early and point them to a route that can produce one instead of stretching a web artifact into that shape.
