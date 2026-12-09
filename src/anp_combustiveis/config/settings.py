from dataclasses import dataclass

@dataclass(frozen=true)
class Settings:
    catalog: str
    schema_landing: str = "landing"
    schema_bronze: str = "bronze"
    schema_silver: str = "silver"
    schema_gold: str = "gold"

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
    def bronze(self):
        return f"{self.catalog}.{self.schema_gold}"

CONFIGS = {
    "dev": Settings(catalog = "anp_dev")
    "prod": Settings(catalog = "anp_prod")
}