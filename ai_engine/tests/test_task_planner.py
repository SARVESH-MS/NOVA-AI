from ai_engine.task_planner.task_planner_service import TaskPlannerService
def test_plan_orders_local_steps():
 assert TaskPlannerService(None).plan('Research, build, test')[0]['title']=='Research'
