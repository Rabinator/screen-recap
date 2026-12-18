from database import get_connection


def top_programs(conn, limit=10):
    return conn.execute("""
        SELECT process_name,
               SUM((julianday(end_time) - julianday(start_time)) * 86400) AS total_seconds,
               SUM(CASE WHEN is_idle = 0 THEN (julianday(end_time) - julianday(start_time)) * 86400 ELSE 0 END) AS active_seconds,
               SUM(CASE WHEN is_idle = 1 THEN (julianday(end_time) - julianday(start_time)) * 86400 ELSE 0 END) AS afk_seconds
        FROM window_sessions
        GROUP BY process_name
        ORDER BY total_seconds DESC
        LIMIT ?
    """, (limit,)).fetchall()


def top_audio(conn, limit=10):
    return conn.execute("""
        SELECT process_name,
                SUM((julianday(end_time) - julianday(start_time)) * 86400) AS total_seconds
        FROM audio_sessions
        GROUP BY process_name
        ORDER BY total_seconds DESC
        LIMIT ?
    """, (limit,)).fetchall()


def top_background(conn, limit=10):
    return conn.execute("""
        SELECT process_name,
                SUM((julianday(end_time) - julianday(start_time)) * 86400) AS total_seconds
        FROM background_sessions
        GROUP BY process_name
        ORDER BY total_seconds DESC
        LIMIT ?
    """, (limit,)).fetchall()


def format_duration(seconds):
    hours, rest = divmod(int(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}h {minutes:02d}m {secs:02d}s"


if __name__ == "__main__":
    conn = get_connection()
    print("Deine Top-Programme:\n")
    for i, (name, total_seconds, active_seconds, afk_seconds) in enumerate(top_programs(conn), start=1):
        print(f"{i:>2}. {name:<30} gesamt: {format_duration(total_seconds)} \t| aktiv: {format_duration(active_seconds)} \t| afk: {format_duration(afk_seconds)}")

    print("\nHintergrund-Audio:\n")
    for i, (name, total_seconds) in enumerate(top_audio(conn), start=1):
        print(f"{i:>2}. {name:<30} gesamt: {format_duration(total_seconds)}")
    
    print("\nHintergrund-Programme:\n")
    for i, (name, total_seconds) in enumerate(top_background(conn), start=1):
        print(f"{i:>2}. {name:<30} gesamt: {format_duration(total_seconds)}")
    
    conn.close()