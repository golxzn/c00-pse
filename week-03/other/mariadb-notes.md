# MariaDB Notes

[  I  ] We first need to create database:

```
sudo mariadb-install-db --user=mysql --basedir=/usr --datadir=/var/lib/mysql
```

It says:

> Two all-privilege accounts were created.
> One is root@localhost, it has no password, but you need to
> be system 'root' user to connect. Use, for example, sudo mariadb
> The second is mysql@localhost, it has no password either, but
> you need to be the system 'mysql' user to connect.
> After connecting you can set the password, if you would need to be
> able to connect as any of these users with a password and without sudo
>
> See the MariaDB Documentation at https://mariadb.com/docs
>
> Please report any problems at https://mariadb.org/jira
>
> The latest information about MariaDB is available at https://mariadb.org/.
>
> Consider joining MariaDB's strong and vibrant community:
> https://mariadb.org/get-involved/

Which might be important to keep in mind

[  II ] Then, we need to run the routine:

```
sudo systemctl start mariadb
```

[  II ] Then, we need to connect:

```
sudo mariadb
```

```sql
CREATE DATABASE IF NOT EXISTS test_db;
CREATE USER 'test_app'@'localhost' IDENTIFIED BY 'replace-with-a-long-unique-password';
GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, ALTER, INDEX, DROP
ON test_db.* TO 'test_app'@'localhost';
```

I can grant `GRANT ALL PRIVILEGES ON testing.* TO 'test_app'@'localhost';`

