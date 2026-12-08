FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    bash \
    git \
    coreutils \
    grep \
    curl \
    openssh-client \
    less \
    nano \
    tree \
    python3 \
    ca-certificates \
  && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash devuser \
  && echo "devuser:devpass" | chpasswd \
  && mkdir -p /workspace/git_lab

COPY init-lab.sh /usr/local/bin/init-lab.sh
RUN sed -i 's/\r$//' /usr/local/bin/init-lab.sh && chmod +x /usr/local/bin/init-lab.sh

WORKDIR /workspace/git_lab/alice-repo

CMD ["/bin/bash", "-c", "/usr/local/bin/init-lab.sh && exec python3 -m http.server 8080 --directory /workspace/git_lab/docs >/dev/null 2>&1"]
