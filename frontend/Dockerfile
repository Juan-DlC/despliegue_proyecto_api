FROM node:alpine

WORKDIR /app

# Copiamos archivos de dependencias
COPY package*.json ./

# Instalamos dependencias
RUN npm install

# Copiamos el resto del código
COPY . .

# Exponemos el puerto 3000 (ajustar si tu app usa otro)
EXPOSE 3000

# Comando para mantener el contenedor vivo
CMD ["npm", "start"]