FROM eng-docker-dev.artifactory.uscc.com/uscc-ubi8-py311-ora19c:Dec24
MAINTAINER Andrew Spear andrew.spear@uscellular.com
WORKDIR /app
ADD . /app
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt
RUN chmod +x /app/start_api.sh
EXPOSE 8080
CMD /app/start_api.sh