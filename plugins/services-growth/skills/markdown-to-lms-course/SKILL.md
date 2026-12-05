---
name: markdown-to-lms-course
description: Publishes a course written in markdown to a WordPress site as a full LMS course - modules, lessons, quizzes, final assessment, drip schedule, certificate, self-registration mode and access tier - after detecting which LMS plugin is installed, always as a draft for review first. Use when someone says "publish this course to WordPress", "set up this training on our site", "LearnDash version of this course" or "turn this course outline into an online course with self-registration".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to LMS Course

For a services firm, a short online course is one of the best lead magnets and onboarding tools there is: it teaches the method, qualifies the learner and builds trust before a sales call. Building one by hand in an LMS means hundreds of clicks. This skill takes a course written in markdown and creates the whole structure through the LMS plugin's API (course, modules, lessons, quizzes, certificate, registration and access rules), always as a draft, and smoke-tests what it built.

## When to use

- A course, onboarding programme or training series is written and needs to go live on a WordPress site.
- Turning a productized method (see [productize-a-service](../productize-a-service/SKILL.md)) into a free or gated mini-course.

## Inputs

- **Course markdown** with frontmatter including `archetype: online-course` and `access_tier`; modules as H2, lessons as H3, quizzes as `Quiz:` sections, an optional `## Final assessment`.
- **Target site:** a WordPress site you have admin API access to (application password or an equivalent connector). Confirm the site; never assume.
- **LMS plugin:** auto-detected; can be forced. Supported: LearnDash, LifterLMS, Tutor LMS, MasterStudy, LearnPress.
- **Status:** `draft` (default) or `published`.
- **Registration mode:** `open` (default), `email-verified`, `manual-approval`, `invite-only`.
- **Brand:** for the course excerpt, featured image and certificate template.

## Outputs

- The course on the site: course, modules, lessons, quizzes, final assessment, certificate, registration and access configured.
- `<name>_publish.json` next to the source with URLs, IDs, counts and smoke-test results.

## Steps

1. **Validate the source.** Abort if `archetype: online-course` is missing. Done when module, lesson and quiz counts are known.
2. **Resolve site and plugin.** Query the site's plugins or post types and match:

   | Plugin | Post types | REST namespace |
   |---|---|---|
   | LearnDash | `sfwd-courses`, `sfwd-lessons`, `sfwd-topics`, `sfwd-quiz` | `/wp-json/ldlms/v2/` |
   | LifterLMS | `course`, `section`, `lesson`, `llms_quiz` | `/wp-json/llms/v1/` |
   | Tutor LMS | `courses`, `tutor_quiz` | `/wp-json/tutor/v1/` |
   | MasterStudy | `stm-courses` | custom endpoints |
   | LearnPress | `lp_course`, `lp_lesson`, `lp_quiz` | `/wp-json/learnpress/v1/` |

   If none is installed, stop and recommend one (LearnDash for the richest API, LifterLMS as an open-source-friendly option). Done when plugin and namespace are known.
3. **Plan and confirm.** Show the site, plugin, course title, counts, registration mode, access tier and the estimated number of API calls. Ask for explicit confirmation before any write. Done when confirmed.
4. **Create the course** (title, description, branded excerpt, featured image, access mapping) and capture its ID.
5. **Create modules or sections**, one call each, parented to the course.
6. **Create lessons**, parented to their module; body converted to blocks or HTML as the plugin expects; drip schedule if specified (useful for paid and onboarding courses; immediate for free courses).
7. **Create quizzes** from each `Quiz:` section: multiple choice, true or false, or short answer, with correct answers and rationale. Create the final assessment as a separate quiz on the course.
8. **Certificate.** Where the plugin supports it, upload a brand-styled template and award it on completion.
9. **Registration mode.**
   - `open`: site registration on, default role subscriber (the LMS promotes to student on enrolment), no verification.
   - `email-verified`: as open, plus email verification through the plugin or an email-verification add-on.
   - `manual-approval`: self-enrolment off; new users are pending until an admin approves.
   - `invite-only`: registration off; admins create and enrol users via the API.
10. **Access tier** from frontmatter.
    - `free-registered`: one-click enrolment for any registered user.
    - `lead-magnet-gated`: an email-capture form before enrolment (a forms integration or a zero-price access plan).
    - `paid`: connected to a store or the plugin's payment gateway; prices come from the user, never invented.
    - `client-only`: private course; admins enrol users.
11. **Set status** (draft unless the user explicitly asked to publish).
12. **Smoke test.** Fetch the course and one lesson through the API; send a HEAD request to the registration URL. Log failures and warn; do not auto-roll back (the owner may want to inspect partial state).
13. **Save the JSON and report:** course URL (admin preview if draft), registration URL, counts, plugin, smoke-test results, and the next step (review lessons, approve, then switch to published).

## Output format

```json
{
  "course_url": "", "course_post_id": 0,
  "module_count": 0, "lesson_count": 0, "quiz_count": 0,
  "lms_plugin": "", "registration_url": "", "registration_mode": "open",
  "access_tier": "free-registered", "status": "draft",
  "smoke_test": {"course": "ok", "lesson": "ok", "registration": "ok"}
}
```

## Quality checks

- Created as a draft unless publishing was explicitly requested.
- Every module, lesson and quiz in the source exists on the site.
- Open registration has spam protection: a CAPTCHA plugin and registration rate limiting. Report whether they are installed and flag if absent.
- No pricing, client names or contact details beyond the source.

## Pitfalls

- Open registration on a site with no CAPTCHA. It fills with spam accounts within days.
- LearnPress on a production site unless it is already in use; its API is the weakest of the five.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
