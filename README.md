# B² Skills

**104 agent skills for running an AI-enabled services business.**

Services firms win on how well they sell, deliver and run the firm, not on software. These skills hold
the methods we use to do that, written so an AI agent can follow them: which channel to open, how to
package expertise into an offer people can buy, how to validate an idea on evidence before spending on
it, how to hire, and how to run a portfolio of services companies.

They were developed at [TheServicesTree.com](https://theservicestree.com), a private equity firm that
builds and operates services businesses, while running those businesses on
[B²](https://runb2.com), our AI-enabled services platform. This is the first collection we have
published.

## What's inside

| Collection | Skills | For |
|---|---:|---|
| [**GTM Channels**](plugins/gtm-channels/README.md) | 20 | One playbook per sales channel: email, LinkedIn, referrals, partnerships, events, SEO, newsletters, WhatsApp/SMS, phone, platforms, communities, media and PR, and more. |
| [**GTM Strategy**](plugins/gtm-strategy/README.md) | 24 | The decisions around the channels: offer design, tripwire offers, PMF variations, lead magnets, thought leadership, newsjacking, competitive analysis. |
| [**Services Growth**](plugins/services-growth/README.md) | 34 | Weekly marketing work: package a service, write a campaign brief or press release, run LinkedIn outreach, and turn notes into posts, decks, emails, videos and pages. |
| [**Founder Studio**](plugins/founder-studio/README.md) | 13 | Building a new services business: market pain, service ideas, founder-market fit, offer design, PMF validation and a full GTM bootcamp. |
| [**Services Ops**](plugins/services-ops/README.md) | 13 | Running the firm: hiring, HR letters and health checks, performance reviews, acquisition scouting, deal close, exit readiness, backlog value scoring. |

## Install

**Claude Code.** Add the marketplace, then install the collections you want:

```bash
/plugin marketplace add theServicesTree-com/b2-skills
/plugin install gtm-channels@b2-skills
```

**Claude apps.** Zip a skill folder (for example `plugins/gtm-channels/skills/email-playbook/`) and
upload it in your Claude Skills settings.

**Other agents.** Each skill is a folder with a `SKILL.md` in the open
[Agent Skills](https://agentskills.io) format, so any agent that reads that format can use it.

## How the skills are written

Every skill has the same shape: when to use it, inputs, outputs, numbered steps that say what "done"
looks like, then how to measure it or check the output. The full guide is in [CONTRIBUTING.md](CONTRIBUTING.md).
Every skill also keeps to these rules:

- **They run anywhere.** No skill needs B². Where a skill uses a third-party tool, it names the tool
  and says what it is for. We don't sell any of them.
- **Real evidence only.** No skill tells you to invent customers, reviews, quotes, metrics or company
  history. A gap is marked `[needs confirmation]`.
- **Nothing goes out without you.** Every step that sends, posts or publishes asks first and starts as
  a draft.
- **Counts, not rates.** Playbooks record raw counts and work out rates from them, so results from
  different campaigns can be added up.
- **Benchmarks are starting points.** Every number is labelled a starting assumption. Replace it with
  your own once you have enough data.

## Licence

Content is licensed [CC BY 4.0](LICENSE). You may use, adapt and share it, including commercially,
as long as you credit **TheServicesTree.com / B²** and link back to this repository.

A few skills tell the agent to use third-party tools, which have their own licences. For example, the
video skills use [Remotion](https://www.remotion.dev/license), which requires a paid licence for
companies above a certain size.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. A new skill must
follow the shared shape and must be your own work.
