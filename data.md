This is the kind of data that is needed to execute the .ecology() workflow that we have created here.

Data source: GBIF (Global Biodiversity Information Facility) API (Application Programming Interface)

To obtain the data:

The API link is built into the function, so all that is needed is the input of the species1, species2 (if applicable), and the year that is of interest. The link should remain the same, so no further input of API parameters should be involved. There is a limit on the amount of data that can be pulled into the function, so ensure that the species that you are testing has observations that number less than 9000 or will take less than 60s to pull from the GBIF website. 

An example dataset is the GBIF dataset screenshot in our repository. 

The data processing steps that are required to run our code are creating the spatial versions of the data (coordinates with centroids and the spatial GeoDataFrame), filtering out for only the columns needed for our workflow, and creating the count variables. Some of these steps are done before the get_records function is called, as they are 
