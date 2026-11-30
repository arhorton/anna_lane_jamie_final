# anna_lane_jamie_final
This is the final project file for Anna Horton, Lane Erwin, and Jamie Grant for the GEOG592 Final Project. 

Problem: 
As ecologists, we are often meant to understand a species in its entirety before we are able to work on anything related to its preservation or conservation. This often means generating key statistics such as the alpha, beta, and gamma diversities, population density calculations for a variety of spatial units, and creating spatial visualizations for each of the species being studied, among others. This is a time consuming process that prevents scientists from being able to engage in the work as soon as they are able to. With the species that are being researched often classified as IUCN Red List Vulnerable or Endangered, time is of the essence. In North Carolina in particular, we have such a wide taxonomic variety across the state that creating this program will allow for easy comparison. Creating a workflow that can provide some of these statistics as a dataframe output after calling the species from GBIF will be extremely beneficial to the ecological and citizen science communities.

Advantage of our Python Approach: 
This approach will allow for scientists and citizen scientists alike to build an output based on one or two North Carolina species per year. It eliminates computing time and effort and allows for these individuals to engage in the work quicker than would have been possible otherwise. By collecting all of the calculations into one dataframe, a maximum of three parameters need to be entered once and an output can be generated quickly (this time will vary depending on the number of records that are applicable to each species' scientific name). 

Required packages: 
There are a large variety of packages required for the successful execution of this program, but all are loaded in the first code cell of the program to minimize additional user effort. The following are required: time, pandas, geopandas, matplotlib.pyplot, matplotlib.backends.backend_pdf, numpy, and requests. Pandas and geopandas allow us to quickly manipulate the data, both within and outside of the spatial representations of the data. Time allows for the time limit on the get_records function, which will pause execution if it is taking too long to pull the records from the GBIF website. Requests allows for the requests to be made from the GBIF API for the one or two species being compared. Numpy is used to calculate the Shannon-Wiener index that links to the ecology function we created. And finally, matplotlib.pyplot allows for the plotting of various statistical visualizations of the data during the execution of the program. 

Code running instructions: 
To run this code, simply begin with the execution of the first code cell. The first few cells will execute on their own, and then the parametization comes in. Once the fourth cell is reached, the code will jump to the top search bar, where the repository name is usually stored. Here, it will prompt you to input the species1 scientific name, the year, and the species2 scientific name if it is appropriate. The remainder of the code will execute with the inputs that are put in the search bar at this step. 

Available inputs or settings:
The only available inputs for this code are the species1 scientific name, the year, and the species2 scientific name if it is applicable. ecology() is called with just one input of these parameters, but .ecology_map() requires an additional inclusion of the parameters as they are separate calls. The ecology() function takes in both species' and the nc_counties as parameters. 

Expected outputs: 
By the end of the run of just the .ecology() method, you will end up with two dataframes. One will contain the alpha, beta, and gamma, and the second will contain the Shannon-Weiner index, the population density per North Carolina county, and the species evenness. If you execute the second part of our program, otherwise known as ecology_map(), you will be able to generate occurence and population density maps. The second half of the code will require an additional input of the same parameters above because they are designed to be separate entities that can be run if desired. If the mapping function is run, there will be a species occurence map and a population density map output at the end. Additionally, the third half of the code will produce a compiled pdf showing every county in North Carolina. Each page will show a county with species locations plotted, a locator map, and the county's information on species richness, species eveness, and shannon wiener index. It also includes the alpha, beta, and gamma diversity. 

Link to data source:
https://api.gbif.org/v1

One usage example: 

If a plant scientist would like to understand the spatial and ecological distribution of two species of oak tree (this example will use red oak, or Quercus rubra, and the laurel oak, or Quercus laurifolia). They would be able to input species1 as Quercus ruba and species2 as Quercus laurifolia for whichever year they choose. This way, if they were deciding where to go sample these trees, they could rely on the citizen science observations as part of their protocol to decide on this plan and better understand the distribution of these species in relation to each other. If they choose to call .ecology_map(), they will be able to generate a spatial distribution of the species observations themselves and compare their location to the location of these trees across the state during the year that they input. 
![alt text](example_output.png)
[text](NC_Example_Atlas.pdf)
Below is a table using the example
             NAMELSAD       ALAND   area_mi2  count1  density1_per_mi2  \
0     Columbus County  2429920494  87.161404       0          0.000000   
1     Cherokee County  1179842036  42.321010       0          0.000000   
2         Polk County   615606325  22.081838       0          0.000000   
3         Ashe County  1104023356  39.601389       0          0.000000   
4         Dare County   992558552  35.603139       0          0.000000   
..                ...         ...        ...     ...               ...   
95    Franklin County  1273761678  45.689913       0          0.000000   
96     Iredell County  1487784939  53.366941       0          0.000000   
97  Washington County   897456201  32.191812       0          0.000000   
98      Gaston County   921389625  33.050305       1          0.030257   
99     Caswell County  1101995790  39.528660       1          0.025298   

    count2  density2_per_mi2  shannon_wiener  species_richness  \
0        0          0.000000             0.0                 0   
1        0          0.000000             0.0                 0   
2        0          0.000000             0.0                 0   
3        0          0.000000             0.0                 0   
4        3          0.084262            -0.0                 1  

[100 rows x 10 columns]
   alpha_mean_richness_per_county  beta_gamma_over_alpha  gamma_total_species
0                        1.034483               1.933333                    2 

Contributions and acknowledgements: 
Data sources: GBIF API (borrowed from the file that we worked on in class)
Borrowed code: Javier Arce-Nazario's GEOG 592 Python code and Lane Erwin's code from the Atlas coding assignment
Outside assistance: Claude AI, ChatGPPT

Anna Horton's contributions: I fixed the get_records function so that it would apply the way we wanted to work. I then created the spatial joins, translated the created dataframes from non-spatial to spatial based on the North Carolina updated CRS (6543), and created the alpha, beta, gamma diversity, population density, and total species count variable outputs within our ecology() function. I wrote the README file, the limitations of the workflow in the results.md file, and the Contributions and Acknowledgements section in the results.md file. I also wrote part of the data.md file included in this module. As we discovered in class, some of our code was incorrect (it would run when we were not testing it, but as soon as we separated everything out, we ran into issues). I worked on solving those as well. 

Jamie Grant's contributions: I wrote the ecology map funciton that calculates population density and species occurence. Within population density, I created code that calculates county area and then the population data per mi2. This map function creates 2 maps as seen in our code I also created code within the ecology base function to calculate shannon weiner index.

Lane Erwin's contributions: I worked on the code that gets the census, county, and state level data that allows for the inclusion of the spatial data. I based this code off of the code written in class. I wanted to work on our code in jupityer notebook because for me personally, it is easier to see issues in the code and work on them in separate cell blocks rather than being in one cell block in python. So, I researched and used ChatGPT to find a way to write code that would ask for the species and year inputs without needing to use .py and the terminal. This led me to create the code that asks the user, after running the cell block, for the species and year they want to analyze. I wrote part of the code that will pull all the records from GBIFF based off of my old code from previous homeworks. I also helped work on fixing some of our ecology function code. I wrote the species richness and evenness code. I also adapted the code that created a locator map and county map. I adapted the code retrieves all of the species diversity information and compiles it into one function to then be compiled with the locator and county map into one figure to create an atlas of all the counties. For the atlas, I adapted the code from one of my previous homeworks. Also, I was having some issues with creating the atlas and used AI to help me fix these errors I kept getting. I also explained what the results show, how the results address our problem, and described how we check for accuracy in the results.md file.