This is Anna, Lane and Jamie's Results and Contributions file for our Final Project. 

Below is an example output from our workflow. The first one is the normal ecology() method run, and the second is ecology_map(). 

             NAMELSAD       ALAND   area_mi2  count1  density1_per_mi2  \
0     Columbus County  2429920494  87.161404       0          0.000000   
1     Cherokee County  1179842036  42.321010       1          0.023629   
2         Polk County   615606325  22.081838       1          0.045286   
3         Ashe County  1104023356  39.601389       0          0.000000   
4         Dare County   992558552  35.603139       0          0.000000   
..                ...         ...        ...     ...               ...   
95    Franklin County  1273761678  45.689913       0          0.000000   
96     Iredell County  1487784939  53.366941       0          0.000000   
97  Washington County   897456201  32.191812       1          0.031064   
98      Gaston County   921389625  33.050305       2          0.060514   
99     Caswell County  1101995790  39.528660       0          0.000000   

    count2  density2_per_mi2  shannon_wiener  species_richness  \
0        0               0.0             NaN                 0   
1        0               0.0            -0.0                 1   
2        0               0.0            -0.0                 1   
3        0               0.0             NaN                 0   
4        0               0.0             NaN                 0   
..     ...               ...             ...               ...   
95       0               0.0             NaN                 0   
...

[100 rows x 10 columns]
   alpha_mean_richness_per_county  beta_gamma_over_alpha  gamma_total_species
0                        1.310345               1.526316                    2

![alt text](image.png)

Limitations of the workflow:
There are numerous limitations to our workflow, including but not limited to:
1) This workflow can only be conducted for species in North Carolina. The scope was too large for us to make it applicable to the entire state in the time that we have, so we chose to keep it contained within the state. For the future, the scope should be expanded so that the entire country can be included. Currently, if a species observation is outside of the bounds of the North Carolina counties, the algorithm will break and not map the observations into the data frames that are being created within the function. 
2) The code can only pull citizen science observations from GBIF specificially. This is the data source that we worked with in class, so it is the data source that we chose to use for this project. In the future, I think we would need to exchange the get_records function to be able to pull from multiple, more credible data sources such as the Department of Fish and Wildlife or similar. 
3) Only a maximum of two species per year are able to be compared. This is another scope limitation, as we are only able to create so much in the time that we had. In the future, I believe an set of year as paramaters or the option to input more species into the function would be incredibly useful. 
4) The ecological calculations made are relatively simple. Alpha, beta, gamma diversity and similar are often taught in entry-level biology classes. These can be incredibly useful for basic, entry-level characterization, but if any more advanced classification is needed, this function could be expanded to include more complicated ecological measurements that require more inputs and more complex calculations. 


Contributions and acknowledgements: 
Data sources: GBIF API (borrowed from the file that we worked on in class)
Borrowed code: Javier Arce-Nazario's GEOG 592 Python code and Lane Erwin's code from the Atlas coding assignment
Outside assistance: Claude AI, ChatGPPT

Anna Horton's contributions: I fixed the get_records function so that it would apply the way we wanted to work. I then created the spatial joins, translated the created dataframes from non-spatial to spatial based on the North Carolina updated CRS (6543), and created the alpha, beta, gamma diversity, population density, and total species count variable outputs within our ecology() function. I wrote the README file, the limitations of the workflow in the results.md file, and the Contributions and Acknowledgements section in the results.md file. I also wrote part of the data.md file included in this module. As we discovered in class, some of our code was incorrect (it would run when we were not testing it, but as soon as we separated everything out, we ran into issues). I worked on solving those as well. 

Jamie Grant's contributions: I wrote the ecology map funciton that calculates population density and species occurence. Within population density, I created code that calculates county area and then the population data per mi2. This map function creates 2 maps as seen in our code I also created code within the ecology base function to calculate shannon weiner index.