from dataclasses import dataclass
from databricks.sdk.runtime import dbutils

@dataclass(frozen=true)
class Settings:
    catalog: str = dbutils.widgets.get("catalog")
    schema_landing: str = "landing"
    schema_bronze: str = "bronze"
    schema_silver: str = "silver"
    schema_gold: str = "gold"
    schema_control: str = "control"

    @property 
    def landing(self):
        return f"/Volumes/{self.catalog}/{self.schema_landing}"

    @property 
    def bronze(self):
        return f"{self.catalog}.{self.schema_bronze}"
        
    @property 
    def silver(self):
        return f"{self.catalog}.{self.schema_silver}"

    @property 
    def gold(self):
        return f"{self.catalog}.{self.schema_gold}"

    @property 
    def control(self):
        return f"{self.catalog}.{self.schema_control}"