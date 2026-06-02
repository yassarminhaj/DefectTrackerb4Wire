# dbAT++ Report: DefectTracker

- Started: `2026-05-24T14:29:13+00:00`
- Schema: `Y:\SoftwareProjects\FlaskProjects\DefectTracking\Tool_SourceCode\defect-tracker\database\schema.sql`
- Seed: `Y:\SoftwareProjects\FlaskProjects\DefectTracking\Tool_SourceCode\defect-tracker\database\seed.sql`
- Stories: `Y:\SoftwareProjects\FlaskProjects\DefectTracking\Tool_SourceCode\defect-tracker\database\user_stories.md`
- Config: `Y:\SoftwareProjects\FlaskProjects\DefectTracking\Tool_SourceCode\defect-tracker\database\dbat.config.json`
- Database: `postgresql://postgres:***@localhost:5432/defect_tracker_dbat`

## Summary

- Total: 275
- Passed: 275
- Failed: 0

## Results

| Status | ID | Category | Name | Expected | Actual |
|---|---|---|---|---|---|
| PASS | `DBAT-STRUCT-TABLE-app_users` | structural | Table exists: app_users | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-app_users` | structural | Primary key exists: app_users | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-app_users` | structural | Foreign key count: app_users | `>= 2` | `2` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.id` | structural | Column exists: app_users.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.name` | structural | Column exists: app_users.name | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-app_users.name` | structural | Column is not nullable: app_users.name | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.email` | structural | Column exists: app_users.email | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-app_users.email` | structural | Column is not nullable: app_users.email | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.username` | structural | Column exists: app_users.username | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-app_users.username` | structural | Column is not nullable: app_users.username | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.password_hash` | structural | Column exists: app_users.password_hash | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-app_users.password_hash` | structural | Column is not nullable: app_users.password_hash | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.is_active` | structural | Column exists: app_users.is_active | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-app_users.is_active` | structural | Column is not nullable: app_users.is_active | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.default_data_context` | structural | Column exists: app_users.default_data_context | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-app_users.default_data_context` | structural | Column is not nullable: app_users.default_data_context | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.last_login_at` | structural | Column exists: app_users.last_login_at | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.created_at` | structural | Column exists: app_users.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-app_users.created_at` | structural | Column is not nullable: app_users.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.created_by_user_id` | structural | Column exists: app_users.created_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.updated_at` | structural | Column exists: app_users.updated_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-app_users.updated_at` | structural | Column is not nullable: app_users.updated_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-app_users.updated_by_user_id` | structural | Column exists: app_users.updated_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-user_password_events` | structural | Table exists: user_password_events | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-user_password_events` | structural | Primary key exists: user_password_events | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-user_password_events` | structural | Foreign key count: user_password_events | `>= 2` | `2` |
| PASS | `DBAT-STRUCT-COLUMN-user_password_events.id` | structural | Column exists: user_password_events.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-user_password_events.user_id` | structural | Column exists: user_password_events.user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-user_password_events.user_id` | structural | Column is not nullable: user_password_events.user_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-user_password_events.changed_by_user_id` | structural | Column exists: user_password_events.changed_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-user_password_events.change_type` | structural | Column exists: user_password_events.change_type | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-user_password_events.change_type` | structural | Column is not nullable: user_password_events.change_type | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-user_password_events.changed_at` | structural | Column exists: user_password_events.changed_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-user_password_events.changed_at` | structural | Column is not nullable: user_password_events.changed_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-user_password_events.notes` | structural | Column exists: user_password_events.notes | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-projects` | structural | Table exists: projects | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-projects` | structural | Primary key exists: projects | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-projects` | structural | Foreign key count: projects | `>= 2` | `2` |
| PASS | `DBAT-STRUCT-COLUMN-projects.id` | structural | Column exists: projects.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-projects.project_name` | structural | Column exists: projects.project_name | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-projects.project_name` | structural | Column is not nullable: projects.project_name | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-projects.description` | structural | Column exists: projects.description | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-projects.is_active` | structural | Column exists: projects.is_active | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-projects.is_active` | structural | Column is not nullable: projects.is_active | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-projects.created_at` | structural | Column exists: projects.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-projects.created_at` | structural | Column is not nullable: projects.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-projects.created_by_user_id` | structural | Column exists: projects.created_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-projects.updated_at` | structural | Column exists: projects.updated_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-projects.updated_at` | structural | Column is not nullable: projects.updated_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-projects.updated_by_user_id` | structural | Column exists: projects.updated_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-environments` | structural | Table exists: environments | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-environments` | structural | Primary key exists: environments | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-environments` | structural | Foreign key count: environments | `>= 2` | `2` |
| PASS | `DBAT-STRUCT-COLUMN-environments.id` | structural | Column exists: environments.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-environments.environment_name` | structural | Column exists: environments.environment_name | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-environments.environment_name` | structural | Column is not nullable: environments.environment_name | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-environments.environment_scope` | structural | Column exists: environments.environment_scope | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-environments.environment_scope` | structural | Column is not nullable: environments.environment_scope | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-environments.description` | structural | Column exists: environments.description | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-environments.is_active` | structural | Column exists: environments.is_active | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-environments.is_active` | structural | Column is not nullable: environments.is_active | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-environments.sort_order` | structural | Column exists: environments.sort_order | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-environments.sort_order` | structural | Column is not nullable: environments.sort_order | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-environments.created_at` | structural | Column exists: environments.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-environments.created_at` | structural | Column is not nullable: environments.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-environments.created_by_user_id` | structural | Column exists: environments.created_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-environments.updated_at` | structural | Column exists: environments.updated_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-environments.updated_at` | structural | Column is not nullable: environments.updated_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-environments.updated_by_user_id` | structural | Column exists: environments.updated_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-releases` | structural | Table exists: releases | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-releases` | structural | Primary key exists: releases | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-releases` | structural | Foreign key count: releases | `>= 3` | `3` |
| PASS | `DBAT-STRUCT-COLUMN-releases.id` | structural | Column exists: releases.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-releases.project_id` | structural | Column exists: releases.project_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-releases.release_version` | structural | Column exists: releases.release_version | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-releases.release_version` | structural | Column is not nullable: releases.release_version | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-releases.planned_deployment_date` | structural | Column exists: releases.planned_deployment_date | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-releases.actual_deployment_date` | structural | Column exists: releases.actual_deployment_date | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-releases.is_active` | structural | Column exists: releases.is_active | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-releases.is_active` | structural | Column is not nullable: releases.is_active | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-releases.created_at` | structural | Column exists: releases.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-releases.created_at` | structural | Column is not nullable: releases.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-releases.created_by_user_id` | structural | Column exists: releases.created_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-releases.updated_at` | structural | Column exists: releases.updated_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-releases.updated_at` | structural | Column is not nullable: releases.updated_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-releases.updated_by_user_id` | structural | Column exists: releases.updated_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-severity_levels` | structural | Table exists: severity_levels | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-severity_levels` | structural | Primary key exists: severity_levels | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-severity_levels` | structural | Foreign key count: severity_levels | `>= 0` | `0` |
| PASS | `DBAT-STRUCT-COLUMN-severity_levels.id` | structural | Column exists: severity_levels.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-severity_levels.severity_name` | structural | Column exists: severity_levels.severity_name | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-severity_levels.severity_name` | structural | Column is not nullable: severity_levels.severity_name | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-severity_levels.severity_rank` | structural | Column exists: severity_levels.severity_rank | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-severity_levels.severity_rank` | structural | Column is not nullable: severity_levels.severity_rank | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-severity_levels.color_token` | structural | Column exists: severity_levels.color_token | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-severity_levels.is_active` | structural | Column exists: severity_levels.is_active | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-severity_levels.is_active` | structural | Column is not nullable: severity_levels.is_active | `NO` | `NO` |
| PASS | `DBAT-STRUCT-TABLE-priority_levels` | structural | Table exists: priority_levels | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-priority_levels` | structural | Primary key exists: priority_levels | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-priority_levels` | structural | Foreign key count: priority_levels | `>= 0` | `0` |
| PASS | `DBAT-STRUCT-COLUMN-priority_levels.id` | structural | Column exists: priority_levels.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-priority_levels.priority_name` | structural | Column exists: priority_levels.priority_name | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-priority_levels.priority_name` | structural | Column is not nullable: priority_levels.priority_name | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-priority_levels.priority_rank` | structural | Column exists: priority_levels.priority_rank | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-priority_levels.priority_rank` | structural | Column is not nullable: priority_levels.priority_rank | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-priority_levels.is_active` | structural | Column exists: priority_levels.is_active | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-priority_levels.is_active` | structural | Column is not nullable: priority_levels.is_active | `NO` | `NO` |
| PASS | `DBAT-STRUCT-TABLE-workflow_definitions` | structural | Table exists: workflow_definitions | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-workflow_definitions` | structural | Primary key exists: workflow_definitions | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-workflow_definitions` | structural | Foreign key count: workflow_definitions | `>= 2` | `2` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.id` | structural | Column exists: workflow_definitions.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.workflow_name` | structural | Column exists: workflow_definitions.workflow_name | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_definitions.workflow_name` | structural | Column is not nullable: workflow_definitions.workflow_name | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.diagram_json` | structural | Column exists: workflow_definitions.diagram_json | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_definitions.diagram_json` | structural | Column is not nullable: workflow_definitions.diagram_json | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.version_no` | structural | Column exists: workflow_definitions.version_no | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_definitions.version_no` | structural | Column is not nullable: workflow_definitions.version_no | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.is_active` | structural | Column exists: workflow_definitions.is_active | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_definitions.is_active` | structural | Column is not nullable: workflow_definitions.is_active | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.created_at` | structural | Column exists: workflow_definitions.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_definitions.created_at` | structural | Column is not nullable: workflow_definitions.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.created_by_user_id` | structural | Column exists: workflow_definitions.created_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.updated_at` | structural | Column exists: workflow_definitions.updated_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_definitions.updated_at` | structural | Column is not nullable: workflow_definitions.updated_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_definitions.updated_by_user_id` | structural | Column exists: workflow_definitions.updated_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-workflow_transitions` | structural | Table exists: workflow_transitions | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-workflow_transitions` | structural | Primary key exists: workflow_transitions | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-workflow_transitions` | structural | Foreign key count: workflow_transitions | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_transitions.id` | structural | Column exists: workflow_transitions.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_transitions.workflow_definition_id` | structural | Column exists: workflow_transitions.workflow_definition_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_transitions.workflow_definition_id` | structural | Column is not nullable: workflow_transitions.workflow_definition_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_transitions.from_status` | structural | Column exists: workflow_transitions.from_status | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_transitions.from_status` | structural | Column is not nullable: workflow_transitions.from_status | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_transitions.to_status` | structural | Column exists: workflow_transitions.to_status | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_transitions.to_status` | structural | Column is not nullable: workflow_transitions.to_status | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_transitions.display_order` | structural | Column exists: workflow_transitions.display_order | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_transitions.display_order` | structural | Column is not nullable: workflow_transitions.display_order | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_transitions.is_active` | structural | Column exists: workflow_transitions.is_active | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_transitions.is_active` | structural | Column is not nullable: workflow_transitions.is_active | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-workflow_transitions.created_at` | structural | Column exists: workflow_transitions.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-workflow_transitions.created_at` | structural | Column is not nullable: workflow_transitions.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-TABLE-defects` | structural | Table exists: defects | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-defects` | structural | Primary key exists: defects | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-defects` | structural | Foreign key count: defects | `>= 8` | `8` |
| PASS | `DBAT-STRUCT-COLUMN-defects.id` | structural | Column exists: defects.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defects.defect_key` | structural | Column exists: defects.defect_key | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.defect_key` | structural | Column is not nullable: defects.defect_key | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.title` | structural | Column exists: defects.title | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.title` | structural | Column is not nullable: defects.title | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.description` | structural | Column exists: defects.description | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.description` | structural | Column is not nullable: defects.description | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.project_id` | structural | Column exists: defects.project_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.project_id` | structural | Column is not nullable: defects.project_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.module_component` | structural | Column exists: defects.module_component | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defects.environment_id` | structural | Column exists: defects.environment_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.environment_id` | structural | Column is not nullable: defects.environment_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.severity_id` | structural | Column exists: defects.severity_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.severity_id` | structural | Column is not nullable: defects.severity_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.priority_id` | structural | Column exists: defects.priority_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.priority_id` | structural | Column is not nullable: defects.priority_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.current_status` | structural | Column exists: defects.current_status | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.current_status` | structural | Column is not nullable: defects.current_status | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.assigned_to_user_id` | structural | Column exists: defects.assigned_to_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.assigned_to_user_id` | structural | Column is not nullable: defects.assigned_to_user_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.created_by_user_id` | structural | Column exists: defects.created_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.created_by_user_id` | structural | Column is not nullable: defects.created_by_user_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.steps_html` | structural | Column exists: defects.steps_html | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defects.expected_result` | structural | Column exists: defects.expected_result | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.expected_result` | structural | Column is not nullable: defects.expected_result | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.actual_result` | structural | Column exists: defects.actual_result | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.actual_result` | structural | Column is not nullable: defects.actual_result | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.fixed_in_release_id` | structural | Column exists: defects.fixed_in_release_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defects.fix_date` | structural | Column exists: defects.fix_date | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defects.closure_date` | structural | Column exists: defects.closure_date | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defects.created_at` | structural | Column exists: defects.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.created_at` | structural | Column is not nullable: defects.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.updated_at` | structural | Column exists: defects.updated_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.updated_at` | structural | Column is not nullable: defects.updated_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defects.updated_by_user_id` | structural | Column exists: defects.updated_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defects.is_deleted` | structural | Column exists: defects.is_deleted | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defects.is_deleted` | structural | Column is not nullable: defects.is_deleted | `NO` | `NO` |
| PASS | `DBAT-STRUCT-TABLE-defect_inline_assets` | structural | Table exists: defect_inline_assets | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-defect_inline_assets` | structural | Primary key exists: defect_inline_assets | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-defect_inline_assets` | structural | Foreign key count: defect_inline_assets | `>= 3` | `3` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.id` | structural | Column exists: defect_inline_assets.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.defect_id` | structural | Column exists: defect_inline_assets.defect_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_inline_assets.defect_id` | structural | Column is not nullable: defect_inline_assets.defect_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.asset_kind` | structural | Column exists: defect_inline_assets.asset_kind | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_inline_assets.asset_kind` | structural | Column is not nullable: defect_inline_assets.asset_kind | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.original_filename` | structural | Column exists: defect_inline_assets.original_filename | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.storage_key` | structural | Column exists: defect_inline_assets.storage_key | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_inline_assets.storage_key` | structural | Column is not nullable: defect_inline_assets.storage_key | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.content_type` | structural | Column exists: defect_inline_assets.content_type | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_inline_assets.content_type` | structural | Column is not nullable: defect_inline_assets.content_type | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.file_size_bytes` | structural | Column exists: defect_inline_assets.file_size_bytes | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.width_px` | structural | Column exists: defect_inline_assets.width_px | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.height_px` | structural | Column exists: defect_inline_assets.height_px | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.created_by_user_id` | structural | Column exists: defect_inline_assets.created_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.created_at` | structural | Column exists: defect_inline_assets.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_inline_assets.created_at` | structural | Column is not nullable: defect_inline_assets.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.is_deleted` | structural | Column exists: defect_inline_assets.is_deleted | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_inline_assets.is_deleted` | structural | Column is not nullable: defect_inline_assets.is_deleted | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.deleted_at` | structural | Column exists: defect_inline_assets.deleted_at | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_inline_assets.deleted_by_user_id` | structural | Column exists: defect_inline_assets.deleted_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-defect_attachments` | structural | Table exists: defect_attachments | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-defect_attachments` | structural | Primary key exists: defect_attachments | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-defect_attachments` | structural | Foreign key count: defect_attachments | `>= 3` | `3` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.id` | structural | Column exists: defect_attachments.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.defect_id` | structural | Column exists: defect_attachments.defect_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_attachments.defect_id` | structural | Column is not nullable: defect_attachments.defect_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.original_filename` | structural | Column exists: defect_attachments.original_filename | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_attachments.original_filename` | structural | Column is not nullable: defect_attachments.original_filename | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.storage_key` | structural | Column exists: defect_attachments.storage_key | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_attachments.storage_key` | structural | Column is not nullable: defect_attachments.storage_key | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.content_type` | structural | Column exists: defect_attachments.content_type | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.file_extension` | structural | Column exists: defect_attachments.file_extension | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.file_size_bytes` | structural | Column exists: defect_attachments.file_size_bytes | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_attachments.file_size_bytes` | structural | Column is not nullable: defect_attachments.file_size_bytes | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.uploaded_by_user_id` | structural | Column exists: defect_attachments.uploaded_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.uploaded_at` | structural | Column exists: defect_attachments.uploaded_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_attachments.uploaded_at` | structural | Column is not nullable: defect_attachments.uploaded_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.is_deleted` | structural | Column exists: defect_attachments.is_deleted | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_attachments.is_deleted` | structural | Column is not nullable: defect_attachments.is_deleted | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.deleted_at` | structural | Column exists: defect_attachments.deleted_at | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_attachments.deleted_by_user_id` | structural | Column exists: defect_attachments.deleted_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-defect_comments` | structural | Table exists: defect_comments | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-defect_comments` | structural | Primary key exists: defect_comments | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-defect_comments` | structural | Foreign key count: defect_comments | `>= 3` | `3` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.id` | structural | Column exists: defect_comments.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.defect_id` | structural | Column exists: defect_comments.defect_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_comments.defect_id` | structural | Column is not nullable: defect_comments.defect_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.comment_text` | structural | Column exists: defect_comments.comment_text | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_comments.comment_text` | structural | Column is not nullable: defect_comments.comment_text | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.created_by_user_id` | structural | Column exists: defect_comments.created_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_comments.created_by_user_id` | structural | Column is not nullable: defect_comments.created_by_user_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.created_at` | structural | Column exists: defect_comments.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_comments.created_at` | structural | Column is not nullable: defect_comments.created_at | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.updated_at` | structural | Column exists: defect_comments.updated_at | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.is_deleted` | structural | Column exists: defect_comments.is_deleted | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_comments.is_deleted` | structural | Column is not nullable: defect_comments.is_deleted | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.deleted_at` | structural | Column exists: defect_comments.deleted_at | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_comments.deleted_by_user_id` | structural | Column exists: defect_comments.deleted_by_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-TABLE-defect_history_events` | structural | Table exists: defect_history_events | `True` | `True` |
| PASS | `DBAT-STRUCT-PK-defect_history_events` | structural | Primary key exists: defect_history_events | `>= 1` | `1` |
| PASS | `DBAT-STRUCT-FK-defect_history_events` | structural | Foreign key count: defect_history_events | `>= 2` | `2` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.id` | structural | Column exists: defect_history_events.id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.defect_id` | structural | Column exists: defect_history_events.defect_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_history_events.defect_id` | structural | Column is not nullable: defect_history_events.defect_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.event_batch_id` | structural | Column exists: defect_history_events.event_batch_id | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_history_events.event_batch_id` | structural | Column is not nullable: defect_history_events.event_batch_id | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.event_type` | structural | Column exists: defect_history_events.event_type | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_history_events.event_type` | structural | Column is not nullable: defect_history_events.event_type | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.field_name` | structural | Column exists: defect_history_events.field_name | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.old_value` | structural | Column exists: defect_history_events.old_value | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.new_value` | structural | Column exists: defect_history_events.new_value | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.metadata_json` | structural | Column exists: defect_history_events.metadata_json | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_history_events.metadata_json` | structural | Column is not nullable: defect_history_events.metadata_json | `NO` | `NO` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.actor_user_id` | structural | Column exists: defect_history_events.actor_user_id | `True` | `True` |
| PASS | `DBAT-STRUCT-COLUMN-defect_history_events.created_at` | structural | Column exists: defect_history_events.created_at | `True` | `True` |
| PASS | `DBAT-STRUCT-NOTNULL-defect_history_events.created_at` | structural | Column is not nullable: defect_history_events.created_at | `NO` | `NO` |
| PASS | `DBAT-BIZ-001` | business | Severity seed data has four active levels | `True` | `True` |
| PASS | `DBAT-BIZ-002` | business | Priority seed data has four active levels | `True` | `True` |
| PASS | `DBAT-BIZ-003` | business | Active project operational defect count excludes inactive projects | `True` | `True` |
| PASS | `DBAT-BIZ-004` | business | Inactive project defects are retained for audit/history | `True` | `True` |
| PASS | `DBAT-BIZ-005` | business | Test context returns only active Test environment defects | `True` | `True` |
| PASS | `DBAT-BIZ-006` | business | Prod context returns only active Prod environment defects | `True` | `True` |
| PASS | `DBAT-BIZ-007` | business | InProgress allows Fixed and Rejected only | `True` | `True` |
| PASS | `DBAT-BIZ-008` | business | Rejected has no allowed next status | `True` | `True` |
| PASS | `DBAT-BIZ-009` | business | Defects do not use statuses outside active workflow status set | `True` | `True` |
| PASS | `DBAT-BIZ-010` | business | Release rollout contents are derived from defects | `True` | `True` |
| PASS | `DBAT-BIZ-011` | business | Inline assets link to existing defects | `True` | `True` |
| PASS | `DBAT-BIZ-012` | business | Attachments link to existing defects | `True` | `True` |
| PASS | `DBAT-BIZ-013` | business | Comments link to existing defects | `True` | `True` |
| PASS | `DBAT-BIZ-014` | business | History events have event batch IDs | `True` | `True` |
| PASS | `DBAT-BIZ-015` | business | One seeded save action groups multiple history rows | `True` | `True` |
