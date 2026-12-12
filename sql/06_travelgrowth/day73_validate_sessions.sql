SELECT 
    COUNT(*) AS total_sessions,
    COUNT(user_id) AS identified_sessions,
    COUNT(*) FILTER (WHERE user_id IS NULL) AS anonymous_sessions,
    COUNT(DISTINCT session_id) AS unique_session_ids

FROM travelgrowth.sessions;