# Updating the CCMI website
This file give details of how some common website updating tasks can be carried out.

## Adding a student
New students can be added to the [students page](https://ccmi-cdt.org/student_list.html) on the
website by creating a new .qmd file in the `students/` directory. This file should begin with YAML
formatted information about the students between two lines containing only `---`, followed by the
line `{{< academic-webpage >}}` that tells the
[academic-webpage extension](_extensions/mscroggs/academic-webpage) to render an information page
about the student.

The YAML section of the page can include the following fields:

Field                | Required? | Description
-------------------- | --------- | -----------
`name`               | yes       | The student's first name
`surname`            | yes       | The student's surname
`image`              |           | A URL (either starting `../static/people/students` for an image in the repository or `https://` for an image hosted elsewhere
`info`               | yes       | A description of the student's interestes, with each paragraph as a separate list item
`interests`          |           | A list of the student's interests
`research_interests` |           | A list of the student's research interests
`personal_interests` |           | A list of the student's personal interests
`education`          |           | A list of the student's past degrees. Each item in this list can include the fields `instutution` (required), `location`, `degree`, `startdate` and `enddate`
`publications`       |           | A list of the student's publications. Each item in this list can include the fields `authors` (required), `title` (required), `year`, `journal`, `volume`, `number`, `doi`, `note`, `pagestart`, `pageend`
`homepage`           |           | The URL of the student's website
`orcid`              |           | The student's ORCid number
`github`             |           | The student's GitHub username
`linkedin`           |           | The student's LinkedIn ID
`bluesky`            |           | The student's Bluesky handle

## Adding a blog post


## Adding an event

