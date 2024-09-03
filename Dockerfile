FROM eng-docker-dev.artifactory.uscc.com/uscc-centos-py36-ora12c:Apr21
MAINTAINER Andrew Spear andrew.spear@uscellular.com
ARG EXEDIR=SA768-kpi-rest-api


WORKDIR /app
ADD . /app
RUN sleep 300
RUN yum install gcc glibc-devel gcc-c++ openssl cyrus-sasl-devel krb5-libs krb5-workstation librdkafka-devel krb5-devel -y \
    && yum clean all
RUN pip install --upgrade pip
RUN pip config list
RUN pip install --no-cache-dir -r requirements.txt
RUN chmod +x /app/start_adp_api.sh
EXPOSE 8080


CMD /app/start_adp_api.sh
