# What is this
A Group Project which was originally on gitlab which I have cloned the files over onto here for archiving

# Members

+ Aristeidis Sokianos 
+ Konrad Kunkel 
+ Ben Davies 
+ Meadbh Ferguson 
+ Alexander Haub 

# Service Ideas
**(Everyone votes kind of website inspired by the WII - Handling multi user input and votes based on a topic which is randomly chosen)**
+ Conversion - Live conversion of currancy around the world? Maybe some statistics?
+ A ticket system designed for use within a centralised enviornment (eg SSH), several functions, seperate permissions ect 

# Roles:

| Role | Name |
| ------ | ------ |
| App | Ben Davies |
| Tests / CI | Alexander Haub |
|    Automation    |    Konrad Kunkel     |
|    Containers    |    Aristeidis Sokianos    |
|    Docs / demo    |    Meadbh Ferguson    |

# Rules
+ No force pushing to Main.
+ Each Merge Request needs to have at least 1 approval from a team member.

# Clone with HTTPS
https://gitlab.computing.dcu.ie/csc1037-group-j/project-name.git

# Running the project

You need Docker and Docker Compose installed and running.
```bash
make build
make run
```

- Frontend: [http://localhost:5500](http://localhost:5500)
- Backend: [http://localhost:8000](http://localhost:8000)
- API documentation: [http://localhost:8000/docs](http://localhost:8000/docs)

Press Ctrl+C to stop the program, then run `make clean` to remove
the containers.

`make test` currently fails  until the tests are connected.
