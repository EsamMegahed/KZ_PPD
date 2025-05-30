# Stage 1: Build React static files
FROM node:18-alpine AS build

WORKDIR /app

# Copy package.json and yarn.lock first to leverage Docker cache
COPY ./frontend/package.json ./frontend/package-lock.json ./

# Install dependencies
RUN yarn install --frozen-lockfile

# Copy the rest of the application code
COPY ./frontend/ .

# Build the React application
RUN yarn build

# Stage 2: Serve React static files with Nginx
FROM nginx:1.25-alpine

# Copy static files from the build stage
COPY --from=build /app/dist /usr/share/nginx/html

# # Switch to a non-root user
# RUN chown -R nginx:nginx /usr/share/nginx/html
# USER nginx

# Expose port 80
EXPOSE 80

# Start Nginx
CMD ["nginx", "-g", "daemon off;"]

# # Optional: Add a health check
# HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
#   CMD curl -f http://localhost/ || exit 1