CoreHR 系统权限全景拆解：涵盖组织、薪酬、合同与员工全模块

如果你正在对接 CoreHR 人力资源系统，一定会遇到一长串以 "corehr" 开头的接口权限标识。这些标识决定了哪些模块可以读取、写入、修改或删除。为了方便开发者和管理员快速检索，我们将所有权限按业务领域重新归类，逐一列出如下。

【审批组与组织草稿】
- 组织草稿岗位变更读取权限：corehr:approval_groups.orgdraft_position_change:read
- 审批组读取权限：corehr:approval_groups:read

【授权管理】
- 业务伙伴授权读取：corehr:authorization.bp:read
- 授权读取：corehr:authorization:read
- 授权写入：corehr:authorization:write

【业务伙伴（BP）查询】
- 按部门获取BP读取：corehr:bp.get_by_department:read
- BP列表读取：corehr:bp.list:read

【公共数据】
- 基础数据读取：corehr:common_data.basic_data:read
- ID转换读取：corehr:common_data.id.convert:read
- 元数据读取：corehr:common_data.meta_data:read
- 元数据写入：corehr:common_data.meta_data:write
- 预置数据读取：corehr:common_data.preset_data:read
- 预置数据写入：corehr:common_data.preset_data:write

【公司信息】
- 公司读取：corehr:company:read
- 公司写入：corehr:company:write

【薪酬管理】
- 保险读取：corehr:compensation.insurance:read
- 一次性付款读取：corehr:compensation.lump_sum_payment:read
- 一次性付款写入：corehr:compensation.lump_sum_payment:write
- 重复付款删除：corehr:compensation.recurring_payment:delete
- 重复付款读取：corehr:compensation.recurring_payment:read
- 重复付款更新：corehr:compensation.recurring_payment:update
- 重复付款写入：corehr:compensation.recurring_payment:write
- 社保调整记录读取：corehr:compensation.social_adjust_record:read
- 社保档案读取：corehr:compensation.social_archive:read
- 社保计划读取：corehr:compensation.social_plan:read
- 薪酬档案写入：corehr:compensation_archive:write
- 薪酬档案描述变更读取：corehr:compensation_archive_detail.change_description:read
- 薪酬档案指标读取：corehr:compensation_archive_detail.indicators:read
- 薪酬档案项目读取：corehr:compensation_archive_detail.items:read
- 薪酬档案计划读取：corehr:compensation_archive_detail.plan:read
- 薪酬档案薪酬等级读取：corehr:compensation_archive_detail.salary_level:read
- 薪酬档案详情读取：corehr:compensation_archive_detail:read
- 薪酬变更原因读取：corehr:compensation_change_reason:read
- 薪酬指标读取：corehr:compensation_indicator:read
- 薪酬项目读取：corehr:compensation_item:read
- 薪酬项目类别读取：corehr:compensation_item_category:read
- 薪酬计划读取：corehr:compensation_plan:read
- 薪酬计划详情指标读取：corehr:compensation_plan_detail.indicators:read
- 薪酬计划详情项目读取：corehr:compensation_plan_detail.items:read
- 薪酬标准读取：corehr:compensation_standards:read

【合同管理】
- 合同公司读取：corehr:contract.company:read
- 合同公司写入：corehr:contract.company:write
- 合同期限读取：corehr:contract.period:read
- 合同期限写入：corehr:contract.period:write
- 合同创建：corehr:contract:create
- 合同读取：corehr:contract:read
- 合同写入：corehr:contract:write

【核心系统权限】
- 核心HR权限：corehr:corehr
- 核心HR只读权限：corehr:corehr:readonly

【成本中心与分配】
- 成本分配读取：corehr:cost_allocation:read
- 成本分配写入：corehr:cost_allocation:write
- 成本中心读取：corehr:cost_center:read
- 成本中心写入：corehr:cost_center:write
- 默认成本中心读取：corehr:default_cost_center:read
- 默认成本中心写入：corehr:default_cost_center:write

【部门与自定义组织】
- 自定义组织读取：corehr:custom_org:read
- 自定义组织写入：corehr:custom_org:write
- 部门成本中心ID读取：corehr:department.cost_center_id:read
- 部门自定义字段读取：corehr:department.custom_fields:read
- 部门经理搜索读取：corehr:department.manager.search:read
- 部门经理读取：corehr:department.manager:read
- 部门操作日志读取：corehr:department.operation_log:read
- 部门组织搜索读取：corehr:department.organize.search:read
- 部门组织读取：corehr:department.organize:read
- 部门读取：corehr:department:read
- 部门写入：corehr:department:write

【草稿】
- 草稿读取：corehr:draft:read

【员工管理】
- 员工新增写入：corehr:employee.add:write
- 员工全部BP读取：corehr:employee.all_bp:read
- 员工BP读取：corehr:employee.bp:read
- 员工事件读取：corehr:employee.event:read
- 员工职位数据读取：corehr:employee.job_data:read
- 员工更新写入：corehr:employee.update:write
- 员工读取：corehr:employee:read
- 员工写入：corehr:employee:write

【国际派遣与雇佣（详细字段）】
- 国际派遣读取：corehr:employees.international_assignment:read
- 国际派遣写入：corehr:employees.international_assignment:write
- 国际派遣BT读取：corehr:employment.international_assignment.bt:read
- 国际派遣薪酬类型读取：corehr:employment.international_assignment.compensation_type:read
- 国际派遣薪酬类型写入：corehr:employment.international_assignment.compensation_type:write
- 国际派遣自定义字段APAAS ID读取：corehr:employment.international_assignment.custom_field.apaas_id__c:read
- 国际派遣自定义字段读取：corehr:employment.international_assignment.custom_field:read
- 国际派遣自定义字段写入：corehr:employment.international_assignment.custom_field:write
- 国际派遣工作读取：corehr:employment.international_assignment.job:read
- 国际派遣工作写入：corehr:employment.international_assignment.job:write
- 国际派遣工作族群读取：corehr:employment.international_assignment.job_family:read
- 国际派遣工作族群写入：corehr:employment.international_assignment.job_family:write
- 国际派遣工作等级读取：corehr:employment.international_assignment.job_grade:read
- 国际派遣工作等级写入：corehr:employment.international_assignment.job_grade:write
- 国际派遣工作级别读取：corehr:employment.international_assignment.job_level:read
- 国际派遣工作级别写入：corehr:employment.international_assignment.job_level:write
- 国际派遣岗位读取：corehr:employment.international_assignment.position:read
- 国际派遣岗位写入：corehr:employment.international_assignment.position:write
- 国际派遣服务公司读取：corehr:employment.international_assignment.service_company:read
- 国际派遣服务公司写入：corehr:employment.international_assignment.service_company:write
- 国际派遣每周工时读取：corehr:employment.international_assignment.weekly_working_hours:read
- 国际派遣每周工时写入：corehr:employment.international_assignment.weekly_working_hours:write
- 国际派遣工作日历读取：corehr:employment.international_assignment.work_calendar:read
- 国际派遣工作日历写入：corehr:employment.international_assignment.work_calendar:write
- 国际派遣工作地点读取：corehr:employment.international_assignment.work_location:read
- 国际派遣工作地点写入：corehr:employment.international_assignment.work_location:write
- 国际派遣工作班次读取：corehr:employment.international_assignment.work_shift:read
- 国际派遣工作班次写入：corehr:employment.international_assignment.work_shift:write
- 国际派遣工时类型读取：corehr:employment.international_assignment.working_hours_type:read
- 国际派遣工时类型写入：corehr:employment.international_assignment.working_hours_type:write

【雇佣信息】
- 雇佣薪酬计划档案读取：corehr:employment.archive_cpst_plan:read
- 雇佣任务读取：corehr:employment.assignment:read
- 雇佣任务薪酬组读取：corehr:employment.assignment_pay_group:read
- 雇佣薪酬类型读取：corehr:employment.compensation_type:read
- 雇佣薪酬类型写入：corehr:employment.compensation_type:write
- 雇佣合同类型读取：corehr:employment.contract_type:read
- 雇佣成本中心读取：corehr:employment.cost_center:read
- 雇佣自定义字段读取：corehr:employment.custom_field:read
- 雇佣自定义组织读取：corehr:employment.custom_org:read
- 雇佣自定义组织写入：corehr:employment.custom_org:write
- 雇佣自定义组织字段读取：corehr:employment.custom_org_field:read
- 雇佣自定义组织字段写入：corehr:employment.custom_org_field:write
- 雇佣录用薪资读取：corehr:employment.has_offer_salary:read
- 雇佣工作读取：corehr:employment.job:read
- 雇佣工作等级读取：corehr:employment.job_grade:read
- 雇佣工作等级写入：corehr:employment.job_grade:write
- 雇佣工作级别读取：corehr:employment.job_level:read
- 雇佣工作级别写入：corehr:employment.job_level:write
- 雇佣竞业限制协议读取：corehr:employment.non_compete_covenant:read
- 雇佣竞业限制协议写入：corehr:employment.non_compete_covenant:write
- 雇佣离职原因搜索读取：corehr:employment.offboarding_reason.search:read
- 雇佣离职原因读取：corehr:employment.offboarding_reason:read
- 雇佣路径读取：corehr:employment.pathway:read
- 雇佣路径写入：corehr:employment.pathway:write
- 雇佣薪酬组读取：corehr:employment.pay_group:read
- 雇佣岗位读取：corehr:employment.position:read
- 雇佣岗位写入：corehr:employment.position:write
- 雇佣招聘项目ID读取：corehr:employment.recruitment_project_id:read
- 雇佣读取：corehr:employment:read
- 雇佣写入：corehr:employment:write

【文件操作】
- 文件下载：corehr:file:download
- 文件写入：corehr:file:write

【流程定义】
- 流程定义读取：corehr:flow.definition:read

【国际派遣顶层权限】
- 国际派遣读取：corehr:international_assignment:read
- 国际派遣写入：corehr:international_assignment:write

【工作与职位】
- 工作级别读取：corehr:job.job_level:read
- 工作唯一标识读取：corehr:job.only:read
- 工作读取：corehr:job:read
- 工作写入：corehr:job:write

【职位变动】
- 职位变动公司读取：corehr:job_change.company:read
- 职位变动公司写入：corehr:job_change.company:write
- 职位变动薪酬类型读取：corehr:job_change.compensation_type:read
- 职位变动薪酬类型写入：corehr:job_change.compensation_type:write
- 职位变动合同结束日期读取：corehr:job_change.contract_end_date:read
- 职位变动合同结束日期写入：corehr:job_change.contract_end_date:write
- 职位变动合同编号读取：corehr:job_change.contract_number:read
- 职位变动合同编号写入：corehr:job_change.contract_number:write
- 职位变动合同开始日期读取：corehr:job_change.contract_start_date:read
- 职位变动合同开始日期写入：corehr:job_change.contract_start_date:write
- 职位变动合同类型读取：corehr:job_change.contract_type:read
- 职位变动合同类型写入：corehr:job_change.contract_type:write
- 职位变动成本中心读取：corehr:job_change.cost_center:read
- 职位变动成本中心写入：corehr:job_change.cost_center:write
- 职位变动部门读取：corehr:job_change.department:read
- 职位变动部门写入：corehr:job_change.department:write
- 职位变动直属经理写入：corehr:job_change.direct_manager:write
- 职位变动虚线经理写入：corehr:job_change.dotted_manager:write
- 职位变动雇佣时长类型读取：corehr:job_change.duration_type:read

以上便是 CoreHR 系统中涉及的全部接口权限标识。无论你是在做角色配置、接口调试还是权限审计，建议将此清单收藏备用，按需分配读写能力，避免遗漏关键模块。