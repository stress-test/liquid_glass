-- One FrameTimeline trace per scenario. Keep processes separate across restarts.
-- Count a frame once even if multiple layers share its surface token.
WITH frames AS (
    SELECT a.upid, p.name AS app, a.surface_frame_token,
           MAX(a.dur) AS duration_ns,
           MAX(CASE WHEN a.present_type = 'Late Present' THEN 1 ELSE 0 END) AS late
    FROM actual_frame_timeline_slice AS a
    JOIN process AS p USING (upid)
    WHERE p.name IN ('com.mochy.mochymusic', 'com.mochy.mochymusic.debug')
      AND a.surface_frame_token > 0 AND a.dur > 0
      AND a.present_type IN ('On-time Present', 'Early Present', 'Late Present')
    GROUP BY a.upid, p.name, a.surface_frame_token
), ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY upid ORDER BY duration_ns) AS pos,
           COUNT(*) OVER (PARTITION BY upid) AS n
    FROM frames
)
SELECT app, upid,
       ROUND(MIN(CASE WHEN pos * 100 >= n * 50 THEN duration_ns END) / 1e6, 3) AS p50_ms,
       ROUND(MIN(CASE WHEN pos * 100 >= n * 95 THEN duration_ns END) / 1e6, 3) AS p95_ms,
       SUM(late) AS late_frames, COUNT(*) AS presented_frames
FROM ranked
GROUP BY app, upid
ORDER BY app, upid;
