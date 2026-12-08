# Data dictionary

## Match and gameplay metrics

- `match_id` joins series, maps and rounds. `map_uid` joins maps and rounds. `real_round` numbers played rounds in map order, including overtime. `half` groups rounds by Demo half. `part` identifies the recording segment, within which Demo ticks can be compared.
- `score_for_before`, `score_against_before`, and `score_diff_before` give the Team Spirit perspective before the round. `won`, `map_won`, and `series_won` are observed outcomes at their respective levels. `series_maps_won_before` and `series_maps_lost_before` give the series state as the map begins.
- `signed_round_streak_before` is positive for consecutive wins, negative for consecutive losses and zero at map start. `*_prev_5` uses available preceding rounds on the same map. `equipment_diff` is own minus opponent team equipment value at freeze end.
- `kills`, `deaths`, `damage`, `opening_death`, `traded`, `clutch_vs` and the other personal per-round metrics describe donk. `spirit_opening_kill`, `spirit_lost_after_5v4`, `spirit_lost_after_4v2` and `spirit_peak_alive_advantage` describe the team's round situation.
- `donk_gun_fire_events` and `donk_gun_damage_targets` count recorded firearm events and distinct damaged targets. `first_incoming_angle_deg` gives the angle of the initial recorded gun hit relative to the player orientation, in degrees. `first_gun_damage_to_death_ms` is the elapsed time in milliseconds.
- `side_rear_fast_death_no_fire_candidate` screens for an initial weapon hit at an angle of at least 90 degrees, death within 0.5 seconds and no recorded donk firearm discharge within 2 seconds before death. Smoke and wallbang kills are excluded from this screening rule.
- `donk_fired_first_no_damage_candidate` marks a near-frontal exchange where donk's first recorded shot was earlier and no shot damage to the killer matched the window. Individual shot targets are unavailable. These two fields flag candidates for review.

## Visible-action observations

- `video_id` is a YouTube video ID or `twitch:<id>`. `vod_time_s`, `pre_s` and `post_s` are seconds on that recording's player timeline. For YouTube, use `https://www.youtube.com/watch?v=<id>&t=<seconds>s`. For Twitch, use `https://www.twitch.tv/videos/<id>?t=<hours>h<minutes>m<seconds>s`.
- `player_cam`, `identity_evidence` and `face_quality` refer to the broadcast sample. `face_actions` contains codes for actions visible at that time. A code can be present without an event comparison. `frame_phase` provides context, such as a timeout or broadcast replay.
- `face_action_change_label` belongs to the initial collection. Its eligibility and analysis are described by the pilot results. `frames_checked` and `frames_with_actions` apply only to sampled footage.
- In the matched batch, `family` specifies the comparison, `role` is `case`, `matched_control`, or `quiet_control`, and `set_id` identifies the planned comparison set. `late` means round 16 or later. `trailing` means the pre-round score difference is negative.
- `estimated_vod_s` is the navigation estimate. `aligned_anchor_s` is the reviewed event or quiet-time position for an included window. `anchor_tick` is the original Demo tick. `action_change` is eligible only when `status` is `valid`. The two tracked stills use a consistent camera with recognizable identity and satisfy the timing range in the protocol.
- `camera_missing` means one or both sampled moments lacked the target camera. `face_unclear` means visible action could not be decided. `event_not_bracketed` means the required event timing was unconfirmed. These statuses have a missing `action_change`. The protocol defines handling of additional review states. Counts per planned window can include overlapping events across comparison families.


## Round-end follow-up

- In the follow-up, `deciding_elimination` compares a loss that ends when donk is killed with a win that ends with donk's final kill. `survived_objective` compares wins and losses in which donk remained alive until time expiry, an explosion or a defusal.
- `terminal_reason` contains the Demo's round-end reason. `retained_alive` describes donk at the end of the round. `same_half_pair` identifies comparisons within the same map half. `same_half_anchor` identifies whether the navigation offset used an anchor from that half.
- The follow-up's `control_extension` has two pre-existing cases and two new controls, with an explicit `reused_window_id` for each carried-forward case. The extension samples from previously observable cases, so its coverage is reported separately.


## Same-half survivor cohort

- `survived_round_end` matches one loss and one win on map, Demo part, half, side, broadcast and pre-round trailing status. Both rows require donk to survive the round. The termination reason is kept on each row.
- `active_near_end` indicates recorded donk involvement in firing or damage during the final 8 seconds. `activity_gap_s` is the elapsed time between the last such activity and the end. `navigation` records whether a previous event or map chapter guided the search for the VOD event.
- Results are reported for the fixed cohort and its one-control extension. `reused_window_id` identifies the observed case carried into the extension. The diagrams summarize the annotation rows and link to original organizer broadcasts.

## Observable emotion cues

- `affect_label` is the frame-level appearance code. `affect_evidence` records the visible cues or assessment limits. `affect_method` identifies a visual check or per-image landmark processing with previously reviewed action codes.
- `affect_protocol` names the decision rule version. `self_reported_mood` is blank for the current dataset. Join both the standalone cue index and the combined Release index by `image_id`. [Protocol and cases](AFFECT_LABELS.md)

## Context-informed reaction labels

- `contextual_emotion` is the derived frame-level hypothesis. `contextual_emotion_strength` describes support from the footage and game context. `contextual_emotion_reason` contains the rule codes. `contextual_face_evidence` lists the original appearance evidence.
- In v2, `sequence_supported` uses agreement at adjacent reviewed frames. The source pair is in `contextual_emotion_neighbor_ids`, in chronological order. `context_only` is a very-low-confidence game-context hypothesis for a frame with no direct support for the specific category.
- In v3, `contextual_visual_review` records the AI visual recheck of all 5,043 previously context-only images. It includes `baseline_emotion`, `observation`, `adjacent_frame_ids`, and the reviewed crop's SHA-256. `visual_rechecked` uses the photo observation with game context. `visual_review_limited` retains a situational label after the crop was checked and visual details were limited.
- `emotion_context.nearby_kills` contains same-round Demo events with estimated intervals `relative_s` in seconds from the frame, negative before the frame. `relation` can be `before`, `after`, or `overlaps_frame`. `fully_in_window` flags intervals contained in the 5-second window on either side. Null indicates unavailable alignment. An empty list means no event interval intersects the window.
- `emotion_context.score_before` is the pre-round map score with Spirit first. `alive_diff_interval` is an estimate of remaining Spirit players minus opponents at the frame. `round_result_visible` is present for frames after settlement. `streak_before` measures preceding consecutive results with losses negative.
- `breakdown_review_candidate` is a review flag for a strong visible reaction following adverse events. The nested `episode_id` groups adjacent observations of the same episode. [Protocol and original broadcast cases](CONTEXT_EMOTIONS.md)
