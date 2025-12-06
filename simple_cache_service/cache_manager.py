import os
import lmdb

LMDB_PATH = "lmdb_data"
MAX_DB_SIZE = 1024 * 1024 * 1024  # 1 GB

class SimpleLMDBPersistentCache:
    def __init__(self, db_path: str = LMDB_PATH):
        """
        Initializes the LMDB environment.
        """
        if not os.path.exists(db_path):
            os.makedirs(db_path)
        
        self.env = lmdb.open(
            db_path,
            max_dbs=1,
            map_size=MAX_DB_SIZE
        )

    def set_data(self, key: str, value: str) -> None:
        """
        Stores data in LMDB with a user-defined key.
        The value is stored as bytes.
        """
        key_bytes = key.encode('utf-8')
        value_bytes = value.encode('utf-8')

        with self.env.begin(write=True) as txn:
            txn.put(key_bytes, value_bytes)

    def get_data(self, key: str) -> str | None:
        """
        Retrieves data from LMDB by key.
        Returns the value string or None if not found.
        """
        key_bytes = key.encode('utf-8')
        
        with self.env.begin(write=False) as txn:
            value_bytes = txn.get(key_bytes)
            if value_bytes:
                return value_bytes.decode('utf-8')
            return None

    def delete_data(self, key: str) -> bool:
        """
        Deletes data from LMDB by key.
        Returns True if the key existed and was deleted, False otherwise.
        """
        key_bytes = key.encode('utf-8')
        
        with self.env.begin(write=True) as txn:
            return txn.delete(key_bytes)

    def close(self):
        """
        Closes the LMDB environment.
        """
        self.env.close()
