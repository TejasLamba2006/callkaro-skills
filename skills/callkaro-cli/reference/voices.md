# `cku voices`

list TTS voices, providers and models

### `cku voices`

list TTS voices, providers and models

```
cku voices [options]

--provider <p>                     filter by an account-available provider
--model <m>                        filter by voice model (e.g. sonic-3, bulbul:v3, aura-2)
--language <l>                     filter by language (e.g. hi, en, hi-IN)
--gender <g>                       provider-specific gender (e.g. female or feminine)
--query <text>                     search provider voice names and descriptions
--voice-id <id>                    filter by provider-native voice id
--voice-name <name>                filter by provider-native voice name
--style <style>                    filter by voice style
--locale <locale>                  filter by provider locale
--languages <list>                 languages, comma-separated
--accent <accent>                  filter by accent
--use-cases <list>                 use cases, comma-separated
--category <category>              filter by provider category
--voice-type <type>                filter by voice ownership/type
--high-quality                     only high-quality voices
--voice-ids <list>                 voice ids, comma-separated
--collection-id <id>               filter by collection id
--sort <field>                     provider sort field
--sort-direction <direction>       sort direction: asc | desc
--is-owner                         only voices owned by the account
--include-archived                 include archived voices
--type <type>                      provider-specific voice type
--project-id <id>                  filter by project id
--id <id>                          filter by provider-native id
--limit <n>                        maximum voices to return
--providers                        list providers and their models instead of voices
--fields                           show the voice_configuration keys a provider takes (needs --provider)
--json                             raw JSON
```
