This is Anna, Lane and Jamie's Results and Contributions file for our Final Project. 

Below is an example output from our workflow. The first one is the normal ecology() method run, and the second is ecology_map(). 

             NAMELSAD       ALAND   area_mi2  count1  density1_per_mi2  \
0     Columbus County  2429920494  87.161404       1          0.011473   
1     Cherokee County  1179842036  42.321010       2          0.047258   
2         Polk County   615606325  22.081838       0          0.000000   
3         Ashe County  1104023356  39.601389       0          0.000000   
4         Dare County   992558552  35.603139       0          0.000000   
..                ...         ...        ...     ...               ...   
95    Franklin County  1273761678  45.689913       0          0.000000   
96     Iredell County  1487784939  53.366941       0          0.000000   
97  Washington County   897456201  32.191812       0          0.000000   
98      Gaston County   921389625  33.050305       1          0.030257   
99     Caswell County  1101995790  39.528660       0          0.000000   

    count2  density2_per_mi2  shannon_wiener  species_richness  \
0        0               0.0            -0.0                 1   
1        0               0.0            -0.0                 1   
2        0               0.0             0.0                 0   
3        0               0.0             0.0                 0   
4        0               0.0             0.0                 0   
..     ...               ...             ...               ...   
...

[100 rows x 10 columns]
   alpha_mean_richness_per_county  beta_gamma_over_alpha  gamma_total_species
0                         1.16129               1.722222                    2
Below is the link to the image created by our ecology map function
![alt text](image1.png)

Below is the link to the atlas pdf created for the example species.
[text](NC_Species_Diversity_Atlas.pdf)


What the results show:
The occurence map shows the geographic locations for the selected species in North Carolina. This map helps identify areas where observations are concentrated and counties where few or no observations were recorded. The county-level occurence density is calculated as the number of records divided by the county area, which allows counties fo different sizes to be compared more fairly. This represents recorded occurence density. Species richness measures the number of unique selected species recorded in each county. A species richness of 2 has records for both selected species in that county, while a county with a richness value of 1 has records for only one of the species. Species evenness measures how evenly observations are distributed among the species present. Values closer to 1 indicate a more even distribution of recorded observations and the range is 0 to 1. The Shannon-Wiener Index is a measure of diversity that accounts for both number of different species (richness) and how evenly the observations are distributed among those species (evenness). A higher Shannon-wiener value indicates more diversity and a more balanced distribution of recorded observation among the selected species. Alpha diversity is the average species richness among counties with at least one recorded species. Gamma diversity is the total number of unique selected species recorded across North Carolina. Beta diversity measures how much species composition changes between counties. 

How the results address our project's problem:
The goal of this project was to address the time-consuming process of gathering species occurrence data, calculating ecological statistics, and creating spatial visualizations for ecologists to understand before beginning conservation efforts. This is especially important for Endangered and Vulnerable species as timely access to ecological information can support conservation planning. Our code retrieves GBIF occurrence records, filters them to the selected species and study year, and organizes the data into dataframes. This reduces the need for users to manually download and clean data. The code calculates species richness, species evenness, the Shannon-Wiener Index, and alpha, beta, and gamma diversity. These outputs provide users with a summary of the selected species distributions and diversity patterns. The occurrence map shows where the selected species have been recorded throughout North Carolina. Standardized occurrence density and diversity metrics allow counties to be compared despite differences in geographic size. The county atlas is useful because it organizes the results into individual county pages, which makes the analysis easier and quick to interpret and provides a consistent format for comparing locations across the state.


How accuracy, correctness, and usefulness were checked:
The occurrence records are filtered to include only records from the selected year, records from North Carolina, only human observation records, records were required to have geographic coordinates, and records with geospatial issues were excluded. Also, only exact scientific species name matches are accpted. These filters help reduce geographic errors in the dataset. To ensure spatial accuracy, the occurence records were converted into point geometries using the latitude and longitude coordinates. These points were then projected using the North Carolina Plane coordinate system (EPSG:6543). The points are then spatially joined to county boundaries, which were obtained from the US Census Bureau. The calculations were checked by examining the logic of the formulas and how they were applied. For example, richness should not exceed 2 and species evenness should be between 0 and 1. We also did several checks throughout creating our code by printing statements, looking into the first 5 rows, etc. These checks provide evidence that the calculations are behaving as expected. The usefulness of the code was evaluated by examining if it could successfully transform GBIF occurrence records into ecological statistics and spatial visualizations. 


Limitations of the workflow:
There are numerous limitations to our workflow, including but not limited to:
1) This workflow can only be conducted for species in North Carolina. The scope was too large for us to make it applicable to the entire state in the time that we have, so we chose to keep it contained within the state. For the future, the scope should be expanded so that the entire country can be included. Currently, if a species observation is outside of the bounds of the North Carolina counties, the algorithm will break and not map the observations into the data frames that are being created within the function. 
2) The code can only pull citizen science observations from GBIF specificially. This is the data source that we worked with in class, so it is the data source that we chose to use for this project. In the future, I think we would need to exchange the get_records function to be able to pull from multiple, more credible data sources such as the Department of Fish and Wildlife or similar.
3) Only a maximum of two species per year are able to be compared. This is another scope limitation, as we are only able to create so much in the time that we had. In the future, I believe an set of year as paramaters or the option to input more species into the function would be incredibly useful. 
4) The ecological calculations made are relatively simple. Alpha, beta, gamma diversity and similar are often taught in entry-level biology classes. These can be incredibly useful for basic, entry-level characterization, but if any more advanced classification is needed, this function could be expanded to include more complicated ecological measurements that require more inputs and more complex calculations. 

