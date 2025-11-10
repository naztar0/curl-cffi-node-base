FROM node:24-alpine

WORKDIR /app

RUN apk add --no-cache python3 make g++

COPY --from=protos / /app/protos
COPY . /app
RUN npm i --only=production

RUN mkdir generated
RUN npm run generate-proto

CMD ["npm", "start"]
