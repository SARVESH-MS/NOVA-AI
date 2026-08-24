class PermissionLayer:
 def allow(self,tool):return tool.enabled and all(p in {'local_read','local_compute'} for p in tool.permissions)
