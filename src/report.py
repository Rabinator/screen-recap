from database import get_connection


def top_programs(conn, limit=10):
    return conn.execute("""
        SELECT process_name,
               SUM((julianday(end_time) - julianday(start_time)) * 86400) AS seconds
        FROM sessions
        WHERE process_name != 'IDLE'
        GROUP BY process_name
        ORDER BY seconds DESC
        LIMIT ?
    """, (limit,)).fetchall()


def format_duration(seconds):
    hours, rest = divmod(int(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}h {minutes:02d}m {secs:02d}s"


if __name__ == "__main__":
    conn = get_connection()
    print("Deine Top-Programme:\n")
    for i, (name, seconds) in enumerate(top_programs(conn), start=1):
        print(f"{i:>2}. {name:<30} {format_duration(seconds)}")
    conn.close()