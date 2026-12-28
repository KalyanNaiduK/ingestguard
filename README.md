# ingestguard

Install the package into the project's virtual environment from the project root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -e .
```

Run the example:

```sh
.venv/bin/python -m ingestguard.tp.main
```

This prints `ACTIVE`. The editable installation also supports running
`src/ingestguard/tp/main.py` directly. In your IDE, select `.venv/bin/python`
as the Python interpreter so it uses the environment with the package installed.

# Start your Docker Container with below command (**Development Creds only)

docker run -d \
  --name ingestguard-postgres \
  -e POSTGRES_USER=ingestguard \
  -e POSTGRES_PASSWORD=ingestguard_dev \
  -e POSTGRES_DB=ingestguard \
  -p 5432:5432 \
  -v ingestguard_pgdata:/var/lib/postgresql/data \
  postgres:17


# sql schema Init


CREATE TABLE IF NOT EXISTS documents (
    document_id UUID PRIMARY KEY,
    created_at TIMESTAMPTZ NOT NULL
);

CREATE TABLE IF NOT EXISTS document_versions (
    version_id UUID PRIMARY KEY,
    document_id UUID NOT NULL REFERENCES documents(document_id),
    version_number INTEGER NOT NULL CHECK (version_number >= 1),
    state VARCHAR(30) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL,

    CONSTRAINT uq_document_version
        UNIQUE (document_id, version_number)
);

# Execute this commands to init a tables in DB
docker exec -i ingestguard-postgres \
  psql -U ingestguard -d ingestguard \
  < sql/schema.sql


export INGESTGUARD_TEST_DATABASE_URL="postgresql://ingestguard:ingestguard_dev@localhost:5432/ingestguard"


additional instructions:
when mentioning a method in class diagram , write on to a seperate file (methods.md) havinng below details :
1. Method Name
2. Args (name:Type)
3. 2-3 lines describing what actions/processing the method responsible for.
4. return Value:Type.