FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc && rm -rf /var/lib/apt/lists/*

COPY . .
RUN pip install --no-cache-dir -r requirements.txt

COPY --from=protos / /app/protos

RUN mkdir generated

# generate gRPC code
RUN python -m grpc_tools.protoc \
    -I/app/protos \
    --python_out=/app/generated \
    --grpc_python_out=/app/generated \
    /app/protos/service.proto

ENV PYTHONPATH=/app:/app/generated

EXPOSE 50051

CMD ["python", "src/server.py"]
