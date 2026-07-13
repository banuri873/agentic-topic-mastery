# Build the Vite SPA, then serve it via nginx which also reverse-proxies /api → the api service
# (same-origin, so the SSO session cookie and the SSE stream both work).
FROM node:20-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
