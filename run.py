
import os
from app import create_app
from app.config import DevelopmentConfig, ProductionConfig

# Determine the configuration class based on environment variables
config_class = DevelopmentConfig
if os.environ.get('FLASK_ENV') == 'production':
    config_class = ProductionConfig

app = create_app(config_class)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
