# How does body mass vary across penguin species?

![Body mass distributions by species](body-mass.png)

Among 342 records with a body mass and species, the sample median was **5,000 g for Gentoo** and **3,700 g for both Adelie and Chinstrap**. The box plot shows the distributions within each group. These observations describe this sample; island, year and sex were not controlled for.

## Reproduce

From this folder run `python -m pip install -r requirements.txt`, then `python analyze.py`. The script reads the included CSV, drops two rows missing the required fields, groups by species and writes summary.csv and body-mass.png.

**Interview walkthrough:** Explain why you dropped rows only for the variables used in the comparison. Compare the median with the mean, then explain why group averages alone hide the overlap between individual birds.

Data from the [Palmer Penguins project](https://allisonhorst.github.io/palmerpenguins/), collected by Kristen Gorman and the Palmer Station Long Term Ecological Research program. [Source CSV](https://github.com/allisonhorst/palmerpenguins/blob/main/inst/extdata/penguins.csv).
