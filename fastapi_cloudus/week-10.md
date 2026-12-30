### Q. Why do database operations live in a separate file from the routes?

**Answer:** We keep database operations in a separate file so that routes only handle API requests, while the CRUD file takes care of database-related work. This keeps the code organized, easier to understand, and easier to manage when we need to make changes.