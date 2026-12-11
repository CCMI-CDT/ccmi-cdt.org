# Updating the CCMI website
This file give details of how some common website updating tasks can be carried out.

## Adding a student
New students can be added to the [students page](https://ccmi-cdt.org/student_list.html) on the
website by creating a new .qmd file in the `students/` directory. This file should begin with YAML
formatted information about the student between two lines containing only `---`, followed by the
line `{{< academic-webpage >}}` that tells the
[academic-webpage extension](_extensions/mscroggs/academic-webpage) to render an information page
about the student.

The YAML section of the page can include the following fields:

Field                | Required? | Description
-------------------- | --------- | -----------
`name`               | yes       | The student's first name
`surname`            | yes       | The student's surname
`cohort`             | yes       | The letter corresponding to the student's cohort: A, B, C, etc.
`info`               | yes       | A description of the student's interests, with each paragraph as a separate list item
`image`              |           | A URL (either starting `../static/people/students` for an image in the repository or `https://` for an image hosted elsewhere
`interests`          |           | A list of the student's interests
`research_interests` |           | A list of the student's research interests
`personal_interests` |           | A list of the student's personal interests
`education`          |           | A list of the student's past degrees. Each item in this list can include the fields `institution` (required), `location`, `degree`, `startdate` and `enddate`
`publications`       |           | A list of the student's publications. Each item in this list can include the fields `authors` (required), `title` (required), `year`, `journal`, `volume`, `number`, `doi`, `note`, `pagestart`, `pageend`
`homepage`           |           | The URL of the student's website
`orcid`              |           | The student's ORCid number
`github`             |           | The student's GitHub username
`linkedin`           |           | The student's LinkedIn ID
`bluesky`            |           | The student's Bluesky handle
`scholar`            |           | The student's Google Scholar id

## Adding a blog post
[Blog posts](https://ccmi-cdt.org/blog/blog_list.html) can be added by creating a new .qmd file in
the `blog/posts` directory. This file should begin with YAML formatted information about the
blog post between two lines containing only `---`, followed by the content of the blog post in
markdown format.

The YAML section of the page can include the following fields:

Field        | Required? | Description
------------ | --------- | -----------
`title`      | yes       | The title of the blog post
`author`     | yes       | The author of the blog post
`date`       | yes       | The date of the blog post in either `YYYY-MM-DD` or `MM/DD/YYYY` format
`summary`    | yes       | A brief blurb that will be displayed on the [blog main page](https://ccmi-cdt.org/blog/blog_list.html)
`categories` |           | A list of categories that the blog post falls into

## Adding an event
[Events](https://ccmi-cdt.org/events/event_list.html) can be added by creating a new .qmd file in
the `events/posts` directory.This file should begin with YAML formatted information about the
event between two lines containing only `---`, followed by a description of the event in
markdown format. The file name of an event should start with the year in which the event is being
held.

The YAML section of the page can include the following fields:

Field        | Required? | Description
------------ | --------- | -----------
`title`      | yes       | The title of the event
`event_date` | yes       | The date of the event in either `YYYY-MM-DD` or `MM/DD/YYYY` format
`summary`    | yes       | A brief blurb that will be displayed on the [event list](https://ccmi-cdt.org/events/event_list.html)
`date`       |           | Date on which the event was posted
`categories` |           | A list of categories that the event falls into
