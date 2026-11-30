This is the kind of data that is needed to execute the .ecology() workflow that we have created here.

Data source: GBIF (Global Biodiversity Information Facility) API (Application Programming Interface)

To obtain the data:

The API link is built into the get_records function, so all that is needed is the input of the species1, species2 (if applicable), and the year that is of interest. The link should remain the same, so no further input of API parameters should be involved. There is a limit on the amount of data that can be pulled into the function, so ensure that the species that you are testing has observations that number less than 9000 or will take less than 60s to pull from the GBIF website. 

An example dataset is the GBIF dataset screenshot in our repository. 

The data processing steps that are required to run our code are creating the spatial versions of the data (coordinates with centroids, the spatial GeoDataFrame, and the nc_counties map), filtering out for only the columns needed for our workflow, and creating the count variables. Most of the nc_counties steps (creating the coordinates with centroids and the map of the counties that allows for visualization early) are done before the get_records function is called, and the remainder of the data cleaning steps are completed after the raw data is pulled in from GBIF. Filtering down the columns and adding a count column to the end of the filtered dataframe eliminates all unneccessary information and allows for the diversity measures to be easily calculated. Making the dataframes spatial allows for the population density calculation to be done within the body of the ecology() function easily. All data cleaning steps are designed to filter out any superfluous data and columns. 
