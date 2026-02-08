# =========================================
# Stage 1: Build the Next.js Application
# =========================================
FROM node:24-alpine AS builder

WORKDIR /app

# Copy package files and install dependencies
COPY package.json package-lock.json* ./
RUN --mount=type=cache,target=/root/.npm npm ci

# Copy source code
COPY . .

# Build the Next.js application
RUN npm run build

# =========================================
# Stage 2: Serve with Node.js
# =========================================
FROM node:24-alpine AS runner

WORKDIR /app

# Install production dependencies only
COPY --from=builder /app/package*.json ./
RUN npm ci --only=production

# Copy the built application
COPY --from=builder --chown=node:node /app/.next/standalone ./
COPY --from=builder --chown=node:node /app/.next/static ./.next/static
COPY --from=builder --chown=node:node /app/public ./public

# Create a non-root user
RUN adduser --system --uid 1001 nodejs
USER nodejs

EXPOSE 3000

ENV PORT=3000

# Start the Next.js app
CMD ["node", "server.js"]