import sys

from create_endpoint import create_endpoint
from create_index import create_index

if len(sys.argv) < 2:
    print("Usage: python main.py [dev|demo]")
    sys.exit(1)

environment = sys.argv[1]

if environment == "dev":
    from configs import dev_config as config

elif environment == "demo":
    from configs import demo_config as config

else:
    raise Exception("Invalid environment")

# Create Endpoint
create_endpoint(config)

# Create Vector Index
create_index(config)

print("Setup Completed Successfully")