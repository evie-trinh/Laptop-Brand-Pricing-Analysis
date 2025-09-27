import pandas as pd
import matplotlib.pyplot as plt

# Dataframe -> Excel Table
# Series -> Single row or column
dataframe = pd.read_csv("uncleaned.csv")

# Initial Inspection Phase - First Question???
print(f"Shape: {dataframe.shape}")
print(f'Info: {dataframe.info()}')
print(f'Description: {dataframe.describe()}')



# DATA CLEANING
# Handle Missing Values

# dataframe.replace("?", pd.NA, inplace=True)

critical_cols = ["Company","Cpu","Gpu","Memory","Weight","Price"]
dataframe = dataframe.dropna(subset=critical_cols)

# Drop Duplicates
dataframe = dataframe.drop_duplicates()
print(f'NEW SHAPE: {dataframe.shape}')


# Standardize our Data (Convert Data Types) - 
dataframe["Weight"] = dataframe["Weight"].str.replace("kg","", regex=False) #2.3kg 
dataframe["Weight"] = pd.to_numeric(dataframe["Weight"], errors="coerce")


# OPSys -> Windows 10, Mac 
dataframe["OpSys"]  = dataframe["OpSys"].str.replace(" ","_", regex=False)

# Extract CPU speed from the "Cpu" column
# Intel Core i5 2.3GHz -> [Intel, Core, i5, 2.3GHZ]

def extract_cpu(cpu):
    try:
        return float(cpu.split()[-1][:-3])
    except:
        return 0


# Feature Enginnering -> Making a new column in our dataset
dataframe["cpu_speed"] = dataframe["Cpu"].apply(extract_cpu)
print(dataframe.info())


# Convert memory into MB -> 128GB SSD

def extract_memory(memory):
    new_mem = memory.split()
    if "GB" in new_mem[0]:
        return float(new_mem[0].replace("GB","")) * 1024
    elif "TB" in new_mem[0]:
        return float(new_mem[0].replace("TB","")) * 1024 * 1024

dataframe["Memory_MB"] = dataframe['Memory'].apply(extract_memory)

# Fill in any missing values with the avgs
dataframe['Weight'] = dataframe['Weight'].fillna(dataframe['Weight'].mean())
dataframe['Price'] = dataframe['Price'].fillna(dataframe['Price'].mean())
dataframe['cpu_speed'] = dataframe['cpu_speed'].fillna(dataframe['cpu_speed'].mean())
dataframe['Memory_MB'] = dataframe['Memory_MB'].fillna(dataframe['Memory_MB'].mean())

# DATA FILTERING - Conditions

# Filter laptops with a CPU speed greater than 2.5 GHz
cpu_speed = dataframe[dataframe["cpu_speed"]>2.5]

# Filter laptops priced above the average price
laptop_price = dataframe[dataframe["Price"] > dataframe["Price"].mean()]

# Filter laptops with at least 8GB of RAM -> 16GB 
laptop_ram = dataframe[dataframe["Ram"].str.replace("GB","").astype(int) >= 8]

print(cpu_speed.head())
print(laptop_price.head())
print(laptop_ram.head())

# GROUPING DATA

# Group by company and calculate the average price
avg_price_by_company = dataframe.groupby("Company")["Price"].mean()
print(avg_price_by_company)

# Group by RAM size and calculate the avg CPU Speed
avg_cpu_speed = dataframe.groupby("Ram")["cpu_speed"].mean()
print(avg_cpu_speed)
# Group by operating system and calculate the avg weight
avg_weight = dataframe.groupby("OpSys")["Weight"].mean()
print(avg_weight)


# DATA AGGREGATION - Applying many functions at the same time
aggregate_data = dataframe.groupby("Company").agg(
    Average_Price = ("Price", "mean"),
    Total_laptops = ("Price","count"),
    Min_Price = ("Price", "min"),
    Max_Price = ("Price", "max"),
    avg_cpu_speed = ("cpu_speed", "mean"),
    Avg_Memory = ("Memory_MB","mean")
)



# Pivot Tables - Kwargs (keyword arguments)
# Analyze the average price by company




# DATA VISUALIZATION
fig, axs = plt.subplots(2,2, figsize=(12,10))

# Chart 1: Avg Price by Company - Bar
avg_price_by_company.plot(kind='bar', ax=axs[0,0], color='orange')
axs[0,0].set_title("Average Laptop Price by Company")
axs[0,0].set_ylabel("Average Price")

# Chart 2: Count of laptops by ram size - pie
laptop_ram["Ram"].value_counts().plot(kind='pie', ax=axs[0,1])
axs[0,1].set_title("Count of Laptops by RAM Size")

# Chart 3: Avg CPU Speed by Company - Scatter
axs[1,0].scatter(aggregate_data.index, aggregate_data["avg_cpu_speed"], color='red')
axs[1,0].set_title("Average CPU Speed by Company")
axs[1,0].set_ylabel("Average CPU Speed (Ghz)")
axs[1,0].set_xlabel("Company")
axs[1,0].set_xticklabels(aggregated_Data.index, rotation=90)

# Chart 4: Distribution of Price - hist
axs[1,1].hist(dataframe["Price"].dropna(), bins=20, edgecolor="k")
axs[1,1].set_title("Distribution of Laptop Prices")
axs[1,1].set_xlabel("Price")
axs[1,1].set_ylabel("Frequency")

# data["Price"].hist()
plt.tight_layout()

plt.show()


