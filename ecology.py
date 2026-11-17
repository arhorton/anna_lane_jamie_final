#!/usr/bin/env python
# coding: utf-8

# ## .ecology() method coding assignment
# Anna, Jamie, Lane for the GEOG592 Final Project
# 
# **I am currently in my own branch, only push to commit my own branch and the two of them can pull it in

# ## Step One: Building the base function

# The workflow that we will be using includes: 
# - argparse (from previous code); the purpose will be to ensure that we have functions that will run with multiple arguments or with just the one included
# - Packages such as pandas, geopandas, and matplotlib

# LIST OF QUESTIONS FOR JAVIER:
## 1) How to solve the issue where we want to take in one required parameter and have one optional, but we want the calculations to happen the same no matter how many parameters are input?
## 2) How do we create the count variable?

## importing the various packages that I need to write this code
print("Importing packages")
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Ellipse
import argparse ## allows us to run the argparse argument further down
import time
import requests
import math

url_0 = "https://www2.census.gov/geo/tiger/GENZ2024/shp/" # url for census tiger data 
url_county = "cb_2024_us_county_500k.zip" # county level
url_state = "cb_2024_us_state_500k.zip" # state level 

counties = gpd.read_file(url_0+url_county)
nc_counties = counties.loc[counties["STATEFP"] == "37"].copy()
nc_counties.plot(edgecolor="black", facecolor="white")

## creating the parsed arguments
parser = argparse.ArgumentParser(
    description = "A program that generates a list of ecological characteristics")
parser.add_argument("species1", help = "the first species")
print("creating the species1 variable")
parser.add_argument("year", help = "the year in question")
print("creating the year variable")
parser.add_argument("--species2", help = "The second species, if required")
print("creating the species2 variable")
args = parser.parse_args()
species1 = args.species1
species2 = args.species2
year = args.year

## first problem: we want it to only pull the records for one species UNLESS we put in two, then we need it to pull two - how to address that?
species = ["species1", "--species2"]
year = year
api = "https://api.gbif.org/v1"


def get_records(species1, species2=None, year=year, api = api):
    if isinstance(species1, str):
        species1 = [species1]
    if isinstance(species2, str):
        species2 = [species2]

    to_find = [(n, "species1") for n in species1]
    if species2 is not None:
        to_find += [(n, "species2") for n in species2] ## making it so that species 2 is not required, but it can be input

    records = []

    for name, group in to_find:    
    # 1. Find the GBIF taxon identifier for the scientific name.
        response = requests.get(
            f"{api}/species/match",
            params={"name": name, "strict": "true"},
        timeout=60
    )
    response.raise_for_status()
    match = response.json()

    if (
        match.get("matchType") != "EXACT"
        or match.get("rank") != "SPECIES"
    ):
        raise ValueError(f"Check the species name: {name}")

    taxon_key = match.get("acceptedUsageKey", match["usageKey"])

    # 2. Define which occurrence records to request.
    parameters = {
        "taxonKey": taxon_key,
        "country": "US",
        "stateProvince": "North Carolina", # keeping this in here because we are only doing this for North Carolina species
        "year": year,
        "basisOfRecord": "HUMAN_OBSERVATION",
        "occurrenceStatus": "PRESENT",
        "hasCoordinate": "true",
        "hasGeospatialIssue": "false",
        "limit": 300,
        "offset": 0
    }

    # 3. Retrieve successive pages of records.
    species_records = []
    while True:
        response = requests.get(
            f"{api}/occurrence/search",
            params=parameters,
            timeout=60
        )
        response.raise_for_status()
        page = response.json()

        # LIMIT THE NUMBER OF CASES (you can chage it but, the larger the number...the longer the wait)
        if page["count"] > 9000:
            raise ValueError(
                f"{name} has too many records for this example. "
                "Narrow the date range or use a GBIF bulk download."
            )

        for record in page["results"]:
            record["queried_species"] = name
            records["species_group"] = group ## tells you which input it came from

        species_records.extend(page["results"])

        if page.get("endOfRecords") or not page["results"]:
            break

        parameters["offset"] += len(page["results"])
        time.sleep(0.2)

    records.extend(species_records)
    print(f"{name}: {len(group):,} records") 
    return records

species1_df = pd.DataFrame(records)

species1_df = species1_df[
    [
        "scientificName",
        "decimalLatitude",
        "decimalLongitude",
        "year",
        "occurrenceStatus",
        "basisOfRecord",
        "queried_species"
    ]]

species2_df = pd.DataFrame(records)
species2_df = species2_df[
    [
        "scientificName",
        "decimalLatitude",
        "decimalLongitude",
        "year",
        "occurrenceStatus",
        "basisOfRecord",
        "queried_species"
    ]]
print("created the species dataframes")
## only keeping the parameters that we need

## Building the baseline code for ecology()
print("Starting the ecology workflow")
def ecology(species1):
    ## we have to create the count variable, because GBIF doesn't spit it out like we would have hoped
    count = (species1_df.groupby(["scientificName", "queried_species"]).size().unstack(fill_value=0).reindex(columns=["species1", "--species2"])), fill_value=0)
    ## first, we are calculating the sum of the species count variable
    sum(count)
    ## second, we are calculating the alpha, beta, and gamma diversity
    ## alpha
    sum(count)
    ## beta
    ## wait if we're thinking about this realistically and only accuonting for one or two species, we don't need beta or gama as they will be the same every time
    if species2 != "Null":
        x = 0
        if species2$count[x] != species1$count[x]
            (sum(species1) - sum(species2))
    ## gamma
    ## going to need to write a small loop in here to account for the number of species
    if species2 != "Null":
        x = 0
        if species2$count[x] != species1$count[x]
                (sum(species1) - sum(species2))
    ## population density calculation - talk to the girls about this because we would need to add another parameter
    ## shannon weiner index - borrowed the code from Stack Overflow
        sw_index = []
        while True:
            value = input(species1_points)
            if value != NULL:
                x = float(value)
                p = -1 * (x * math.log(x))
                sw_index.append(p)
            else:
                summedsw_index = sum(sw_index)
                return summedsw_index

## moving on to the spatial side of it
## creating points of the species occurence from the species dataframes
points_by_county = gpd.sjoin(
    species1_points,
    contiguous_us[["NAME", "geometry"]],
    how="inner",
    predicate="within"
).drop(columns="index_right")

## here is the function that will allow for the creation of a map
def ecology_map(county, ax): ## no periods in the title, it doesn't like that

    selected = nc_counties[
        nc_counties["NAME"] == county
    ]

    count = selected["species1_Count"].iloc[0]

    message = (
        "There are " + str(count) +
        " recorded {species1} occurrences in " +
        county + " County."
    ) ## double check on how to reference both the variable and a specific column within it

    ax.text(
        0.05, 0.85,
        "f{species1} OCCURRENCES", ## double check this too
        transform=ax.transAxes,
        fontsize=13,
        fontweight="bold",
        color="darkgreen"
    )

    ax.text(
        0.05, 0.55,
        str(count), ## putting the count of individuals of the species in there
        transform=ax.transAxes,
        fontsize=35,
        fontweight="bold",
        color="darkgreen"
    )

    ax.text(
        0.05, 0.25,
        message, ## already assigned a message from earlier
        transform=ax.transAxes,
        fontsize=12,
        wrap=True,
        va="top"
    )

    ax.set_axis_off()

## make them a geojson
# Maybe control by taxons
# maybe just diversity of tree species

