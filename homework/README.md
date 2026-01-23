### Question 1. Understanding Docker images
Run docker with the python:3.13 image. Use an entrypoint bash to interact with the container.

bash
```
$ docker run -it --rm --entrypoint=bash python:3.13
```
What's the version of pip in the image?
``correct answer is 25.3``
Bash
```
root@451e131ac314:/# pip --version
pip 25.3 from /usr/local/lib/python3.13/site-packages/pip (python 3.13)
```
---

### Question 2. Understanding Docker networking and docker-compose
Given the following docker-compose.yaml, what is the hostname and port that pgadmin should use to connect to the postgres database?

``correct answer is:``
```
db:5432
postgres:5432
```
Because the question want how pgadmin connect to db? 

Hostname db service name: db or postgres

Port: 5432. Not 5433 because this only connect windows.

---

 ### Question 3. Counting short trips
 Answer is 8007

For the trips in November 2025 (lpep_pickup_datetime between '2025-11-01' and '2025-12-01', exclusive of the upper bound), how many trips had a trip_distance of less than or equal to 1 mile?
```
select 
	count(*)
from 
	"DB_TRIP"
WHERE
	lpep_dropoff_datetime between '2025-11-01' AND '2025-12-01'
	AND trip_distance <= 1;
```
---
### Question 4. Longest trip for each day
Which was the pick up day with the longest trip distance? Only consider trips with trip_distance less than 100 miles (to exclude data errors).
	
Answer: 2025-11-14
```
SELECT
	*
FROM
	"DB_TRIP"
WHERE trip_distance <100
ORDER BY  trip_distance desc
```
---

### Question 5. Biggest pickup zone
Which was the pickup zone with the largest total_amount (sum of all trips) on November 18th, 2025?

Answer: East Harlem North

```
SELECT
	z."Zone",
	SUM(t."total_amount") as earning
FROM
	"DB_TRIP" as t
JOIN "DB_ZONE" as z ON t."PULocationID" = z."LocationID"
WHERE
	t."lpep_pickup_datetime" >= '2025-11-18' AND t.lpep_pickup_datetime < '2025-11-19'
GROUP BY
	z."Zone"
ORDER BY 
	earning DESC
LIMIT 1;
```

### Question 6. Largest tip
For the passengers picked up in the zone named "East Harlem North" in November 2025, which was the drop off zone that had the largest tip?

Answer: Yorkville West
```
SELECT zdo."Zone" as birakilma_yeri, t."tip_amount" as bahsis 
FROM "DB_TRIP" as t
JOIN "DB_ZONE" as zpu ON t."PULocationID" = zpu."LocationID"
JOIN "DB_ZONE" as zdo ON t."DOLocationID" = zdo."LocationID"
WHERE lpep_pickup_datetime>= '2025-11-01'
	AND lpep_pickup_datetime < '2025-12-01'
	AND zpu."Zone" = 'East Harlem North'
ORDER BY 
    t.tip_amount DESC
```

### Question 7. Terraform Workflow
Which of the following sequences, respectively, describes the workflow for:

Downloading the provider plugins and setting up backend,
Generating proposed changes and auto-executing the plan
Remove all resources managed by terraform`

Answer: terraform init, terraform apply -auto-approve, terraform destroy