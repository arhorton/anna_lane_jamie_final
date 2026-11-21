# anna_lane_jamie_final

This is the final project file for Anna Horton, Lane Erwin, and Jamie Grant for the GEOG592 Final Project. 

Problem: 
As ecologists, we are often meant to understand a species in its entirety before we are able to work on anything related to its preservation or conservation. This often means generating key statistics such as the alpha, beta, and gamma diversities, population density calculations for a variety of spatial units, and creating spatial visualizations for each of the species being studied, among others. This is a time consuming process that prevents scientists from being able to engage in the work as soon as they are able to. With the species that are being researched often classified as IUCN Red List Vulnerable or Endangered, time is of the essence. In North Carolina in particular, we have such a wide taxonomic variety across the state that creating this program will allow for easy comparison. Creating a workflow that can provide some of these statistics as a dataframe output after calling the species from GBIF will be extremely beneficial to the ecological and citizen science communities.

Advantage of our Python Approach: 
This approach will allow for scientists and citizen scientists alike to build an output based on one or two North Carolina species per year. It eliminates computing time and effort and allows for these individuals to engage in the work quicker than would have been possible otherwise. By collecting all of the calculations into one dataframe, a maximum of three parameters need to be entered once and an output can be generated quickly (this time will vary depending on the number of records that are applicable to each species' scientific name). 

Required packages: 
There are a large variety of packages required for the successful execution of this program, but all are loaded in the first code cell of the program to minimize additional user effort. The following are required: time, pandas, geopandas, matplotlib.pyplot, and requests. Pandas and geopandas allow us to quickly manipulate the data, both within and outside of the spatial representations of the data. Time allows for the time limit on the get_records function, which will pause execution if it is taking too long to pull the records from the GBIF website. Requests allows for the requests to be made from the GBIF API for the one or two species being compared. And finally, matplotlib.pyplot allows for the plotting of various statistical visualizations of the data during the execution of the program. 

Code running instructions: 
To run this code, simply begin with the execution of the first code cell. The first few cells will execute on their own, and then the parametization comes in. Once the fourth cell is reached, the code will jump to the top search bar, where the repository name is usually stored. Here, it will prompt you to input the species1 scientific name, the year, and the species2 scientific name if it is appropriate. The remainder of the code will execute with the inputs that are put in the search bar at this step. 

Available inputs or settings:
The only available inputs for this code are the species1 scientific name, the year, and the species2 scientific name if it is applicable. .ecology() is called with just one input of these parameters, but .ecology_map() requires an additional inclusion of the parameters as they are separate calls. 

Expected outputs: 
By the end of the run of just the .ecology() method, you will end up with a dataframe containing the species count, alpha, beta, and gamma diversity, the Shannon-Weiner index, the population density per North Carolina county, and the species evenness. If you execute the second part of our program, otherwise known as .ecology_map(), you will be able to generate an occurence and population density maps. The second half of the code will require an additional input of the same parameters above because they are designed to be separate entities. 

One usage example: 

If a plant scientist would like to understand the spatial and ecological distribution of two species of oak tree (this example will use red oak, or Quercus rubra, and the laurel oak, or Quercus laurifolia). They would be able to input species1 as Quercus ruba and species2 as Quercus laurifolia for whichever year they choose. This way, if they were deciding where to go sample these trees, they could rely on the citizen science observations as part of their protocol to decide on this plan and better understand the distribution of these species in relation to each other. If they choose to call .ecology_map(), they will be able to generate a spatial distribution of the species observations themselves and compare their location to the location of these trees across the state during the year that they input. 
