#!/usr/bin/env python
# coding: utf-8

# ## .ncecology() method final project
# Anna, Jamie, Lane for the GEOG592 Final Project

# ## Step One: Building the base function

# The workflow that we will be using includes: 
# - argparse (from previous code); the purpose will be to ensure that we have functions that will run with multiple arguments or with just the one included
# - Packages such as pandas, geopandas, and matplotlib

# In[51]:


## importing the various packages that I need to write this code
print("Importing packages")
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Ellipse
import time
import requests
import numpy as np
import math


# #### This is the function that allows for the inclusion of the spatial data. 

# In[52]:


url_0 = "https://www2.census.gov/geo/tiger/GENZ2024/shp/" # url for census data 
url_county = "cb_2024_us_county_500k.zip" # county level
url_state = "cb_2024_us_state_500k.zip" # state level 

counties = gpd.read_file(url_0+url_county)
nc_counties = counties.loc[counties["STATEFP"] == "37"].copy()
nc_counties = nc_counties.to_crs(epsg = "6543")
nc_counties.plot(edgecolor="black", facecolor="white")


# In[53]:


## fixing the geometry columns for population density calculations later on
nc_counties["Lon"] = nc_counties.centroid.geometry.x
nc_counties["Lat"] = nc_counties.centroid.geometry.y


# In[54]:


# This code is asking the user to input the species and year that they want to analyze
species1 = input("Enter the first species (scientific name)")
year = input("Enter the year")

species2 = input("Enter the second species, if wanted (press Enter to skip)")

species = [species1]

if species2.strip():
    species.append(species2)

print("Species selected:", species)
print("Year selected:", year)


# #### This is the function that will pull all of the records from GBIF. 
# Users will be asked to input the first species they are looking at, year wanted, and second species (if applicable)

# In[55]:


api = "https://api.gbif.org/v1"

def get_records(species1, species2=None, year=year, api = api):
    if isinstance(species1, str):
        species1 = [species1]
    if isinstance(species2, str):
        species2 = [species2] if species2.strip() else None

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
                record["species_group"] = group ## tells you which input it came from

            species_records.extend(page["results"])

            if page.get("endOfRecords") or not page["results"]:
                break

            parameters["offset"] += len(page["results"])
            time.sleep(0.2)

        records.extend(species_records)
        print(f"{name}: {len(species_records):,} records") 
    return records

records = get_records(species1, species2, year, api)


# In[56]:


cols = ["scientificName", "decimalLatitude", "decimalLongitude", "year", "queried_species", "species_group"]

df = pd.DataFrame(records)
species1 = df[df["species_group"] == "species1"].copy().reindex(columns = cols).reset_index(drop=True)
print("created the first species' dataframe")
species2 = df[df["species_group"] == "species2"].copy().reindex(columns = cols).reset_index(drop=True)
print("created the second species' dataframe, if applicable")

species2.head()


# #### Making the dataframes spatial for the future use (or not) of the .ecology() map functionality that we are building for later

# In[57]:


species1_gdf = gpd.GeoDataFrame(
    species1, 
    geometry = gpd.points_from_xy(species1["decimalLongitude"], species1["decimalLatitude"]),
    crs = "EPSG:4326"
).to_crs(6543)
print("created the first species df")

##
species2_gdf = gpd.GeoDataFrame(
    species2, 
    geometry = gpd.points_from_xy(species2["decimalLongitude"], species2["decimalLatitude"]),
    crs = "EPSG:4326"
).to_crs(6543)
print("created the second species df")


# In[58]:


## creating the count variable
count1 = len(species1_gdf)
print(count1)
count2 = len(species2_gdf)
print(count2)
species1_gdf["count1"] = count1
species2_gdf["count2"] = count2
print("created the count variable and attached it to each of the dataframes")


# In[59]:


## calculating the area of each of the polygons for the population density calculation later on
nc_counties["area_m2"] = nc_counties.geometry.area


# #### Creating the baseline code for the .ecology() function

# In[60]:


obs_by_county1 = gpd.sjoin(
    species1_gdf,
    nc_counties[["NAMELSAD", "geometry"]],
    how="inner",
    predicate="within"
).drop(columns="index_right")


# In[61]:


obs_by_county2 = gpd.sjoin(
    species2_gdf,
    nc_counties[["NAMELSAD", "geometry"]],
    how="inner",
    predicate="within"
).drop(columns="index_right")


# In[63]:


## testing each part of the code to make sure that they all operate properly

# This is the start of the ecology function

M2_PER_MI2 = 27_878_400 ## for the specific NC CRS

## pulls out the shannon index function so that it can be called within the function and we don't have to worry about indentation and nested functions
def shannon_index(*observations):
                combined = pd.concat(observations)
                counts = combined.groupby(["NAMELSAD", "scientificName"]).size()
                p = counts / counts.groupby(level="NAMELSAD").transform("sum")
                h = -(p * np.log(p)).groupby(level="NAMELSAD").sum()
                h= h.clip(lower=0) # Remove negative zero
                return h.rename("shannon_wiener")

def ecology(species1, species2=None, counties=None):

    # Determine if one or two species were selected
    obs_list = [species1] if species2 is None else [species1, species2]

    ## creating a row per county
    ecology_df = nc_counties[["NAMELSAD", "ALAND"]].copy()
    ecology_df["area_mi2"] = ecology_df["ALAND"] / M2_PER_MI2
    print("created a row per county!")

    ## counts and density per species 
    for i, obs in enumerate(obs_list, start=1):
          n = obs.groupby("NAMELSAD").size().rename(f"count{i}")
          ecology_df = ecology_df.merge(n, on="NAMELSAD", how="left")
          ecology_df[f"count{i}"] = ecology_df[f"count{i}"].fillna(0).astype(int)
          ecology_df[f"density{i}_per_mi2"] = ecology_df[f"count{i}"] / ecology_df["area_mi2"]
    print("created counts and density per species!")

    ## shannon-weiner pull
    ecology_df = ecology_df.merge(shannon_index(*obs_list).reset_index(), on = "NAMELSAD", how = "left")
    ecology_df["shannon_wiener"] = ecology_df["shannon_wiener"].fillna(0)
    print("Added the calculated Shannon-Wiener Index!")

    ## richness and evenness 
    richness = (pd.concat(obs_list).groupby("NAMELSAD")["scientificName"].nunique().rename("species_richness"))
    ecology_df = ecology_df.merge(richness, on = "NAMELSAD", how = "left")
    ecology_df["species_richness"] = ecology_df["species_richness"].fillna(0).astype(int)

    r = ecology_df["species_richness"]
    ecology_df["species_evenness"] = ecology_df["shannon_wiener"] / np.log(r.where(r > 1))
    print("Calculated the species richness and evenness!")

    ## alpha, beta, gamma diversity calculations
    gamma = pd.concat(obs_list)["scientificName"].nunique()
    alpha = r[r>0].mean()
    summary = pd.DataFrame({
            "alpha_mean_richness_per_county": [alpha],
            "beta_gamma_over_alpha": [gamma / alpha], 
            "gamma_total_species": [gamma], })
    print("calculated the alpha, beta, and gamma diversity!")
    return ecology_df, summary

ecology_df, diversity_summary = ecology(obs_by_county1, obs_by_county2, nc_counties) 
print(ecology_df)
print(diversity_summary)


# In[64]:


def ecology_map(ax, species1):

    # Spatially join GBIF observations to NC counties
    joined = gpd.sjoin(
        species1_gdf,
        nc_counties,
        how="left",
        predicate="within"
    )

    # First map: Species Occurrences
    nc_counties.plot(
        ax=ax[0],
        facecolor="whitesmoke",
        edgecolor="gray",
        linewidth=0.3
    )

    species1_gdf.plot(
        ax=ax[0],
        color="red",
        markersize=3,
        alpha=0.5
    )
    species_name = species1['queried_species'].iloc[0]
    ax[0].set_title(f"{species_name} Species Occurrences")
    ax[0].set_axis_off()

    # Second map: Occurrence Density
    M2_PER_MI2 = 27_878_400

    # Number of observations per county
    occurrence_count = joined.groupby("NAME").size()

    # County area in square miles
    nc_counties["area_mi2"] = (
        nc_counties.geometry.area / M2_PER_MI2
    )

    occurrence_map = nc_counties.copy()

    # Calculate number of occurrences per county
    occurrence_map["occurrences"] = (
        occurrence_map["NAME"].map(occurrence_count).fillna(0)
    )

    # Calculate occurrence density
    occurrence_map["occurrence_density"] = (
        occurrence_map["occurrences"] /
        occurrence_map["area_mi2"]
    )

    occurrence_map.plot(
        ax=ax[1],
        column="occurrence_density",
        cmap="Blues",
        legend=True,
        edgecolor="gray",
        linewidth=0.5
    )

    ax[1].set_title(f"{species_name} Population Density")
    ax[1].set_axis_off()

    return ax


# In[65]:


fig, ax = plt.subplots(1, 2, figsize=(18, 7))

ecology_map(ax, species2)

plt.tight_layout()
plt.show()


# #### This is the function that will merge the county data with the ecology data
# 

# In[66]:


print(ecology_df[
    ["species_richness",
     "shannon_wiener",
     "species_evenness"]
].describe())


# In[42]:


atlas_counties = nc_counties.merge(ecology_df.drop(columns=["geometry", "ALAND"], errors="ignore"), on="NAMELSAD", how="left")


# In[43]:


# This is creating the species occurences dataframe that will be used to create the atlas
specie_occurences = pd.concat(
    [obs_by_county1, obs_by_county2],
    ignore_index=True
)
print("Total occurences:", len(specie_occurences))


# In[44]:


# This code is retrieving alpha, beta, and gamma diversity 

alpha = diversity_summary["alpha_mean_richness_per_county"].iloc[0]

beta = diversity_summary["beta_gamma_over_alpha"].iloc[0]

gamma = diversity_summary["gamma_total_species"].iloc[0]

print(f"Alpha diversity: {alpha}")
print(f"Beta diversity: {beta}")
print(f"Gamma diversity: {gamma}")


# In[45]:


# This is creating the county occurence map for the atlas
def county_map(county, ax):
    selected = atlas_counties[atlas_counties["NAME"] == county]

    selected.plot(
        ax=ax,
        edgecolor="black",
        facecolor="#dce8d5"
    )

    county_name = selected["NAMELSAD"].iloc[0]

    selected_occurences = specie_occurences[
        specie_occurences["NAMELSAD"] == county_name
    ]

    if not selected_occurences.empty:
        for species_name, species_records in(
            selected_occurences.groupby("queried_species")
        ):
            species_records.plot(
                ax=ax,
                markersize=8,
                alpha=0.7,
                label=species_name
                )
        ax.legend(
            title="Species",
            loc="upper right",
            fontsize=8,
            title_fontsize=10
        )
    ax.set_title(f"{county_name} Species Occurrences")

    ax.set_axis_off()


# In[46]:


# This is creating the North Carolina locator map for the atlas
def locator_map(county, ax):
    selected = atlas_counties[atlas_counties["NAME"] == county]
    print("selected rows:", len(selected), "| total counties:", len(atlas_counties))
    atlas_counties.plot(ax=ax, edgecolor="gray", facecolor="white")
    # Highlight the selected county
    selected.plot(ax=ax, edgecolor="black", facecolor="crimson", zorder=3)
    ax.set_title(f"Locator Map: {county}")
    ax.set_axis_off()
    print("axis off:", not ax.axison, "| xlim:", ax.get_xlim())


# ### This is creating the county diversity information panel for the atlas

# In[47]:


def county_info(county, ax):

    selected = atlas_counties[
        atlas_counties["NAME"] == county
    ]

    row = selected.iloc[0]
# Retrieve the metrics
    shannon = row["shannon_wiener"]
    richness = row["species_richness"]
    evenness = row["species_evenness"]

# Retrieve the counts for each species
    count1 = row.get("count1", 0)
    count2 = row.get("count2", 0)

    if pd.isna(count1):
        count1 = 0
    if pd.isna(count2):
        count2 = 0

    total_occurrences = int(count1) + int(count2)

    #Formatting the message if there are missing values
    def format_value(value):
        if pd.isna(value):
            return "N/A"
        else:
            return f"{value:.2f}"

    # County information text
    message = (
        f"Recorded occurences: {total_occurrences}\n\n"
        f"Species richness: {format_value(richness)}\n\n"
        f"Species evenness: {format_value(evenness)}\n\n"
        f"Shannon-Wiener Index: {format_value(shannon)}\n\n"
        f"Alpha diversity: {format_value(alpha)}\n\n"
        f"Beta diversity: {format_value(beta)}\n\n"
        f"Gamma diversity: {format_value(gamma)}"
    )

    ax.text(
        0.05, 0.85,
        "COUNTY DIVERSITY STATISTICS",
        transform=ax.transAxes,
        fontsize=13,
        fontweight="bold",
        color="darkgreen"
    )

    ax.text(
        0.05, 0.25,
        message,
        transform=ax.transAxes,
        fontsize=12,
        wrap=True,
        va="top"
    )

    ax.set_axis_off()


# #### This is the function that is putting all of the maps together onto one figure for the atlas
# 

# In[48]:


# Create map panels
def county_figure(county, pdf):
    fig = plt.figure(figsize=(12, 8))

    ax_county = fig.add_axes([0.05, 0.23, 0.55, 0.54])
    ax_locator = fig.add_axes([0.05, 0.08, 0.25, 0.12])
    ax_info = fig.add_axes([0.65, 0.30, 0.30, 0.40])

# Add maps and information
    county_map(county, ax_county)
    locator_map(county, ax_locator)
    county_info(county, ax_info)

# Page heading
    fig.text(
        0.05, 0.94,
        "NORTH CAROLINA / SPECIES DIVERSITY ATLAS",
        fontsize=10,
        color="darkgreen"
    )

    fig.text(
        0.05, 0.87,
        county + " County",
        fontsize=28,
        fontweight="bold"
    )

# Footer
    fig.text(
        0.05, 0.03,
        "Source: GBIF occurrence records | U.S. Census Bureau county boundaries",
        fontsize=9,
        color="gray"
    )

    fig.text(
        0.05, 0.05,
        f"Study year: {year}",
        fontsize=9,
        color="gray"
    )
# Save the page to the PDF
    pdf.savefig(fig, dpi=50)
    plt.close(fig)


# In[49]:


from matplotlib.backends.backend_pdf import PdfPages 


# In[ ]:


# This is creating the atlas in a PDF format with each county having its own page

with PdfPages("NC_NC_Species_Diversity_Atlas.pdf") as pdf:
    for county in nc_counties["NAME"]:
        print(f"Creating page for {county} County")
        county_figure(county, pdf)

