# CCMI-CDT

This repository hosts the [CCMI CDT website](https://ccmi-cdt.org).

## Editing the website
Details of how to make common changes to the website are outlined in the
[contributor guide](CONTRIBUTING.md).

Changes can be made by either pushing to a new branch on this repository, or by forking the 
repository and making changes on the fork. All CCMI students should have permissions to push 
new branches to this repo -- if you don't have this permission but should, please talk to 
[Matthew Scroggs](https://github.com/mscroggs).

Members of the CCMI leadership team are able to merge changes into the main branch of the
repository, which will put the changes live on the website.

### Previewing changes locally
To preview the website locally install [Quarto](https://quarto.org/) (a static site generator 
with quite powerful features to integrate formulas, program outputs or other scientific 
content). To view the site run the follwing command in the website directory:

```bash
quarto preview
```

Alternatively, you can install VS Code's Quarto plugin and use its preview function.

If you are using an older version of quarto, you may need to remove the file CLAUDE.md locally 
in order to get the website to build.

## License
The content of the CCMI website and this repository is licensed under a
[Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International license](LICENSE.txt).

Code included in the [_extensions](_extensions) folder is licensed under the license included 
in each folder.
