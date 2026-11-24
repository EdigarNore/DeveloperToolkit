import json

# A simple OpenAPI specification
api_documentation = {
    "openapi": "3.1.0",
    "info": {
        "title": "TRG Casting API",
        "description": "API documentation for managing casting applications.",
        "version": "1.0.0"
    },
    "servers": [
        {
            "url": "https://api.example.com",
            "description": "Production server"
        }
    ],
    "paths": {
        "/applications": {
            "get": {
                "summary": "Retrieve casting applications",
                "description": "Returns a list of casting applications.",
                "responses": {
                    "200": {
                        "description": "Applications retrieved successfully."
                    },
                    "500": {
                        "description": "Internal server error."
                    }
                }
            },
            "post": {
                "summary": "Submit a casting application",
                "description": "Creates a new casting application.",
                "responses": {
                    "201": {
                        "description": "Application created successfully."
                    },
                    "400": {
                        "description": "Invalid application data."
                    }
                }
            }
        }
    }
}

# Display the documentation as formatted JSON
print(json.dumps(api_documentation, indent=4))
