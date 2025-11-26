FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y curl wget iputils-ping ca-certificates nano less && apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /work
CMD ["/bin/bash"]
