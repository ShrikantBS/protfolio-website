# Use official Node runtime as a parent image
FROM node:20-alpine

# Set working directory
WORKDIR /app

# Copy dependency structures
COPY package*.json /app/

# Install dependencies
RUN npm install

# Copy application assets
COPY . /app/

# Expose Vite local development port
EXPOSE 5173

# Run application in development mode with host exposure flags
CMD ["npm", "run", "dev", "--", "--host"]