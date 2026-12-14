# Standalone MySQL 8.4 + Web UI (Adminer) Docker Setup

This guide sets up a standalone MySQL `8.4.13` database alongside **Adminer** (a lightweight browser-based database UI) without requiring external networks or existing office project containers.

---

## 1. Operating System Prerequisites

### Linux (Ubuntu / Debian / Fedora)
1. Install **Docker Engine** and the **Docker Compose plugin** (`docker-compose-plugin`).
2. Ensure your user has permission to run Docker without `sudo`:
   ```bash
   sudo usermod -aG docker \$USER
   newgrp docker
   ```
3. **Network Note:** `172.17.0.1` is the default Docker bridge gateway IP on Linux and works automatically when connecting from another container.

### Windows (Windows 10 / 11)
1. Install **Docker Desktop for Windows** (with the **WSL 2** backend enabled).
2. Open Docker Desktop and wait until the engine status shows **Running**.
3. **Network Note:** Docker Desktop uses `host.docker.internal` instead of `172.17.0.1` to reach host ports from inside a container. See Section 4 if your app has `172.17.0.1` hardcoded.

### macOS (Intel & Apple Silicon M1/M2/M3/M4)
1. Install **Docker Desktop for Mac**.
2. **Apple Silicon Note:** The `docker-compose.yml` below includes `platform: linux/x86_64`. Docker Desktop on Apple Silicon handles this automatically via Rosetta emulation, or you can remove that line to run the native ARM64 image faster.
3. **Network Note:** Like Windows, macOS uses `host.docker.internal` instead of `172.17.0.1`. See Section 4 if your app has `172.17.0.1` hardcoded.

---

## 2. Project Setup

1. Create a new folder on your laptop (e.g., `mysql-standalone`) and navigate into it:
   ```bash
   mkdir mysql-standalone && cd mysql-standalone
   ```

2. Create a file named `docker-compose.yml` and paste the following configuration:

   ```yaml
   services:
     database:
       container_name: database
       image: mysql:8.4.13
       platform: linux/x86_64
       ports:
         - "1234:3306"
       volumes:
         - ./db_data:/var/lib/mysql
         # Uncomment the line below ONLY if you also copy your mysql-conf folder over
         # - ./mysql-conf:/etc/mysql/conf.d:ro
       restart: always
       environment:
         MYSQL_ROOT_PASSWORD: root
         MYSQL_DATABASE: artcw_dev_db
         MYSQL_USER: artcw_dev_user
         MYSQL_PASSWORD: artcw_dev_pass

     adminer:
       image: adminer
       container_name: mysql_adminer
       restart: always
       ports:
         - "8080:8080"
       depends_on:
         - database
   ```

3. Start the database and UI in the background:
   ```bash
   docker compose up -d
   ```

---

## 3. Accessing the Web UI (Adminer)

1. Open your browser and visit: **`http://localhost:8080`**
2. Log in using these credentials:
   * **System:** `MySQL`
   * **Server:** `database` *(matches the service name in `docker-compose.yml`)*
   * **Username:** `root` *(or `artcw_dev_user`)*
   * **Password:** `root` *(or `artcw_dev_pass`)*
   * **Database:** `artcw_dev_db` *(optional)*

---

## 4. Connecting Your Application (`host` & `port`)

Depending on your operating system and where your application runs, use the following connection values:

| Where Your App Runs | Operating System | `host` | `port` |
| :--- | :--- | :--- | :--- |
| **Inside another Docker container** | **Linux** | `172.17.0.1` | `1234` |
| **Inside another Docker container** | **Windows / macOS** | `host.docker.internal` | `1234` |
| **Directly on your laptop** (local IDE/terminal) | **Linux / Windows / macOS** | `127.0.0.1` or `localhost` | `1234` |

### Keeping `'host': '172.17.0.1'` Hardcoded on Windows or macOS
If your application is running inside a Docker container on **Windows or macOS** and you cannot change `'host': '172.17.0.1'` in your code, add `extra_hosts` to **your application's** `docker-compose.yml`:

```yaml
extra_hosts:
  - "172.17.0.1:host-gateway"
```

---

## 5. Backing Up and Restoring `.sql` Dumps

### Option A: Using the Terminal (Recommended for Large Databases)

#### 1. Back Up (Office Laptop)
Export `artcw_dev_db` into a file named `backup.sql` while the `database` container is running:
```bash
docker exec database mysqldump -u root -proot --databases artcw_dev_db > backup.sql
```
*(Note: There is no space between `-p` and `root`. Ignore any CLI password security warning—it goes to `stderr` and does not affect `backup.sql`.)*

#### 2. Transfer & Restore (Second Laptop)
Copy `backup.sql` into your `mysql-standalone` folder, wait 10–15 seconds after `docker compose up -d` for MySQL to finish initializing, and run the command for your OS:

* **Linux / macOS / Git Bash:**
  ```bash
  docker exec -i database mysql -u root -proot < backup.sql
  ```
* **Windows (PowerShell):**
  ```powershell
  Get-Content backup.sql | docker exec -i database mysql -u root -proot
  ```
* **Windows (Command Prompt / CMD):**
  ```cmd
  docker exec -i database mysql -u root -proot < backup.sql
  ```

### Option B: Using the Adminer Web UI (Best for Small Dumps < 20 MB)
* **Export:** Log into Adminer -> select **`artcw_dev_db`** -> click **Export** -> select **Output:** `save` and **Format:** `SQL` -> click **Export**.
* **Import:** Log into Adminer on your second laptop (`http://localhost:8080`) -> select **`artcw_dev_db`** -> click **Import** -> upload your `.sql` file -> click **Execute**.

---

## 6. Useful Management Commands

* **Check container status:**
  ```bash
  docker compose ps
  ```
* **View MySQL logs:**
  ```bash
  docker compose logs -f database
  ```
* **Stop containers (keeps your database data):**
  ```bash
  docker compose stop
  ```
* **Stop and remove containers (keeps `./db_data` folder):**
  ```bash
  docker compose down
  ```
