from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    catalog: str 
    schema_landing: str = "landing"
    schema_bronze: str = "bronze"
    schema_silver: str = "silver"
    schema_gold: str = "gold"
    schema_control: str = "control"

    @property 
    def landing_anp(self):
        return f"/Volumes/{self.catalog}/{self.schema_landing}/anp_raw"

    @property 
    def bronze_anp(self):
        return f"{self.catalog}.{self.schema_bronze}.fuel_price"
        
    @property 
    def silver(self):
        return f"{self.catalog}.{self.schema_silver}.fuel_price"

    @property 
    def gold(self):
        return f"{self.catalog}.{self.schema_gold}.fuel_latest_prices"

    @property 
    def control_files(self):
        return f"{self.catalog}.{self.schema_control}.control_files"