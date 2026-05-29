
docker network create \
  --driver bridge \
  --subnet 192.168.69.0/24 \
  --gateway 192.168.69.1 \
  mrs_sim_net