# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreAgentProjectTaskStatusResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'task_id': 'str',
        'agent_project_id': 'str',
        'name': 'str',
        'description': 'str',
        'status': 'str',
        'abnormal_reason': 'str',
        'subtasks': 'list[CoreAgentProjectTaskSubtask]',
        'subtask_progress': 'CoreAgentProjectTaskSubtaskProgress',
        'metadata': 'dict(str, str)',
        'created_by': 'str',
        'created_at': 'datetime',
        'updated_at': 'datetime'
    }

    attribute_map = {
        'task_id': 'task_id',
        'agent_project_id': 'agent_project_id',
        'name': 'name',
        'description': 'description',
        'status': 'status',
        'abnormal_reason': 'abnormal_reason',
        'subtasks': 'subtasks',
        'subtask_progress': 'subtask_progress',
        'metadata': 'metadata',
        'created_by': 'created_by',
        'created_at': 'created_at',
        'updated_at': 'updated_at'
    }

    def __init__(self, task_id=None, agent_project_id=None, name=None, description=None, status=None, abnormal_reason=None, subtasks=None, subtask_progress=None, metadata=None, created_by=None, created_at=None, updated_at=None):
        r"""UpdateCoreAgentProjectTaskStatusResponse

        The model defined in huaweicloud sdk

        :param task_id: 任务ID，标准UUID格式。
        :type task_id: str
        :param agent_project_id: 项目ID，标准UUID格式。
        :type agent_project_id: str
        :param name: 任务名称，支持中文。
        :type name: str
        :param description: 任务描述，即下发给 Coordinator 的任务指令。
        :type description: str
        :param status: 任务状态。RUNNING 运行中；ABNORMAL 运行中异常；COMPLETED 已完成；FAILED 失败；STOPPED 已停止；RUNNING/ABNORMAL 为非终态。
        :type status: str
        :param abnormal_reason: 运行中异常原因，非 ABNORMAL 时为空。
        :type abnormal_reason: str
        :param subtasks: 子任务状态快照，只读，按上报顺序展示。由主 Agent 按 A2A 协议采集后随主任务状态统一上报，系统不为子任务提供单独的状态接口。
        :type subtasks: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtask`]
        :param subtask_progress: 
        :type subtask_progress: :class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtaskProgress`
        :param metadata: 调用方自定义的键值对，用于记录任务来源/上下文（如来源 agent、channel、topic、外部任务 ID）；平台不解释键值含义，创建后不可修改。键 1-64 字符，值 0-1024 字符，最多 20 对。只读。
        :type metadata: dict(str, str)
        :param created_by: 创建者标识，取请求身份的principalUrn。
        :type created_by: str
        :param created_at: 创建时间，UTC时间，格式yyyy-MM-dd&#39;T&#39;HH:mm:ss&#39;Z&#39;。
        :type created_at: datetime
        :param updated_at: 最近更新时间，UTC时间，格式yyyy-MM-dd&#39;T&#39;HH:mm:ss&#39;Z&#39;。
        :type updated_at: datetime
        """
        
        super().__init__()

        self._task_id = None
        self._agent_project_id = None
        self._name = None
        self._description = None
        self._status = None
        self._abnormal_reason = None
        self._subtasks = None
        self._subtask_progress = None
        self._metadata = None
        self._created_by = None
        self._created_at = None
        self._updated_at = None
        self.discriminator = None

        if task_id is not None:
            self.task_id = task_id
        if agent_project_id is not None:
            self.agent_project_id = agent_project_id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if status is not None:
            self.status = status
        if abnormal_reason is not None:
            self.abnormal_reason = abnormal_reason
        if subtasks is not None:
            self.subtasks = subtasks
        if subtask_progress is not None:
            self.subtask_progress = subtask_progress
        if metadata is not None:
            self.metadata = metadata
        if created_by is not None:
            self.created_by = created_by
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at

    @property
    def task_id(self):
        r"""Gets the task_id of this UpdateCoreAgentProjectTaskStatusResponse.

        任务ID，标准UUID格式。

        :return: The task_id of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: str
        """
        return self._task_id

    @task_id.setter
    def task_id(self, task_id):
        r"""Sets the task_id of this UpdateCoreAgentProjectTaskStatusResponse.

        任务ID，标准UUID格式。

        :param task_id: The task_id of this UpdateCoreAgentProjectTaskStatusResponse.
        :type task_id: str
        """
        self._task_id = task_id

    @property
    def agent_project_id(self):
        r"""Gets the agent_project_id of this UpdateCoreAgentProjectTaskStatusResponse.

        项目ID，标准UUID格式。

        :return: The agent_project_id of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: str
        """
        return self._agent_project_id

    @agent_project_id.setter
    def agent_project_id(self, agent_project_id):
        r"""Sets the agent_project_id of this UpdateCoreAgentProjectTaskStatusResponse.

        项目ID，标准UUID格式。

        :param agent_project_id: The agent_project_id of this UpdateCoreAgentProjectTaskStatusResponse.
        :type agent_project_id: str
        """
        self._agent_project_id = agent_project_id

    @property
    def name(self):
        r"""Gets the name of this UpdateCoreAgentProjectTaskStatusResponse.

        任务名称，支持中文。

        :return: The name of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateCoreAgentProjectTaskStatusResponse.

        任务名称，支持中文。

        :param name: The name of this UpdateCoreAgentProjectTaskStatusResponse.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this UpdateCoreAgentProjectTaskStatusResponse.

        任务描述，即下发给 Coordinator 的任务指令。

        :return: The description of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdateCoreAgentProjectTaskStatusResponse.

        任务描述，即下发给 Coordinator 的任务指令。

        :param description: The description of this UpdateCoreAgentProjectTaskStatusResponse.
        :type description: str
        """
        self._description = description

    @property
    def status(self):
        r"""Gets the status of this UpdateCoreAgentProjectTaskStatusResponse.

        任务状态。RUNNING 运行中；ABNORMAL 运行中异常；COMPLETED 已完成；FAILED 失败；STOPPED 已停止；RUNNING/ABNORMAL 为非终态。

        :return: The status of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this UpdateCoreAgentProjectTaskStatusResponse.

        任务状态。RUNNING 运行中；ABNORMAL 运行中异常；COMPLETED 已完成；FAILED 失败；STOPPED 已停止；RUNNING/ABNORMAL 为非终态。

        :param status: The status of this UpdateCoreAgentProjectTaskStatusResponse.
        :type status: str
        """
        self._status = status

    @property
    def abnormal_reason(self):
        r"""Gets the abnormal_reason of this UpdateCoreAgentProjectTaskStatusResponse.

        运行中异常原因，非 ABNORMAL 时为空。

        :return: The abnormal_reason of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: str
        """
        return self._abnormal_reason

    @abnormal_reason.setter
    def abnormal_reason(self, abnormal_reason):
        r"""Sets the abnormal_reason of this UpdateCoreAgentProjectTaskStatusResponse.

        运行中异常原因，非 ABNORMAL 时为空。

        :param abnormal_reason: The abnormal_reason of this UpdateCoreAgentProjectTaskStatusResponse.
        :type abnormal_reason: str
        """
        self._abnormal_reason = abnormal_reason

    @property
    def subtasks(self):
        r"""Gets the subtasks of this UpdateCoreAgentProjectTaskStatusResponse.

        子任务状态快照，只读，按上报顺序展示。由主 Agent 按 A2A 协议采集后随主任务状态统一上报，系统不为子任务提供单独的状态接口。

        :return: The subtasks of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtask`]
        """
        return self._subtasks

    @subtasks.setter
    def subtasks(self, subtasks):
        r"""Sets the subtasks of this UpdateCoreAgentProjectTaskStatusResponse.

        子任务状态快照，只读，按上报顺序展示。由主 Agent 按 A2A 协议采集后随主任务状态统一上报，系统不为子任务提供单独的状态接口。

        :param subtasks: The subtasks of this UpdateCoreAgentProjectTaskStatusResponse.
        :type subtasks: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtask`]
        """
        self._subtasks = subtasks

    @property
    def subtask_progress(self):
        r"""Gets the subtask_progress of this UpdateCoreAgentProjectTaskStatusResponse.

        :return: The subtask_progress of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtaskProgress`
        """
        return self._subtask_progress

    @subtask_progress.setter
    def subtask_progress(self, subtask_progress):
        r"""Sets the subtask_progress of this UpdateCoreAgentProjectTaskStatusResponse.

        :param subtask_progress: The subtask_progress of this UpdateCoreAgentProjectTaskStatusResponse.
        :type subtask_progress: :class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtaskProgress`
        """
        self._subtask_progress = subtask_progress

    @property
    def metadata(self):
        r"""Gets the metadata of this UpdateCoreAgentProjectTaskStatusResponse.

        调用方自定义的键值对，用于记录任务来源/上下文（如来源 agent、channel、topic、外部任务 ID）；平台不解释键值含义，创建后不可修改。键 1-64 字符，值 0-1024 字符，最多 20 对。只读。

        :return: The metadata of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: dict(str, str)
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this UpdateCoreAgentProjectTaskStatusResponse.

        调用方自定义的键值对，用于记录任务来源/上下文（如来源 agent、channel、topic、外部任务 ID）；平台不解释键值含义，创建后不可修改。键 1-64 字符，值 0-1024 字符，最多 20 对。只读。

        :param metadata: The metadata of this UpdateCoreAgentProjectTaskStatusResponse.
        :type metadata: dict(str, str)
        """
        self._metadata = metadata

    @property
    def created_by(self):
        r"""Gets the created_by of this UpdateCoreAgentProjectTaskStatusResponse.

        创建者标识，取请求身份的principalUrn。

        :return: The created_by of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: str
        """
        return self._created_by

    @created_by.setter
    def created_by(self, created_by):
        r"""Sets the created_by of this UpdateCoreAgentProjectTaskStatusResponse.

        创建者标识，取请求身份的principalUrn。

        :param created_by: The created_by of this UpdateCoreAgentProjectTaskStatusResponse.
        :type created_by: str
        """
        self._created_by = created_by

    @property
    def created_at(self):
        r"""Gets the created_at of this UpdateCoreAgentProjectTaskStatusResponse.

        创建时间，UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。

        :return: The created_at of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this UpdateCoreAgentProjectTaskStatusResponse.

        创建时间，UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。

        :param created_at: The created_at of this UpdateCoreAgentProjectTaskStatusResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this UpdateCoreAgentProjectTaskStatusResponse.

        最近更新时间，UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。

        :return: The updated_at of this UpdateCoreAgentProjectTaskStatusResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this UpdateCoreAgentProjectTaskStatusResponse.

        最近更新时间，UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。

        :param updated_at: The updated_at of this UpdateCoreAgentProjectTaskStatusResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    def to_dict(self):
        import warnings
        warnings.warn("UpdateCoreAgentProjectTaskStatusResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, UpdateCoreAgentProjectTaskStatusResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
