# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreAgentProjectTaskStatusRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'agent_project_id': 'str',
        'task_id': 'str',
        'body': 'UpdateCoreAgentProjectTaskStatusRequestBody'
    }

    attribute_map = {
        'agent_project_id': 'agent_project_id',
        'task_id': 'task_id',
        'body': 'body'
    }

    def __init__(self, agent_project_id=None, task_id=None, body=None):
        r"""UpdateCoreAgentProjectTaskStatusRequest

        The model defined in huaweicloud sdk

        :param agent_project_id: **参数解释**： 项目ID，用于唯一标识一个项目。可以通过AgentArts智能体运行时控制台的项目列表页或者项目列表接口（ListCoreAgentProjects）获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件&#x60;^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$&#x60;。 **默认取值**： 不涉及。
        :type agent_project_id: str
        :param task_id: **参数解释**： 任务ID，用于唯一标识一个项目任务。可以通过AgentArts智能体运行时控制台或者项目查询接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件&#x60;^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$&#x60;。 **默认取值**： 不涉及。
        :type task_id: str
        :param body: Body of the UpdateCoreAgentProjectTaskStatusRequest
        :type body: :class:`huaweicloudsdkagentarts.v1.UpdateCoreAgentProjectTaskStatusRequestBody`
        """
        
        

        self._agent_project_id = None
        self._task_id = None
        self._body = None
        self.discriminator = None

        self.agent_project_id = agent_project_id
        self.task_id = task_id
        if body is not None:
            self.body = body

    @property
    def agent_project_id(self):
        r"""Gets the agent_project_id of this UpdateCoreAgentProjectTaskStatusRequest.

        **参数解释**： 项目ID，用于唯一标识一个项目。可以通过AgentArts智能体运行时控制台的项目列表页或者项目列表接口（ListCoreAgentProjects）获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件`^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`。 **默认取值**： 不涉及。

        :return: The agent_project_id of this UpdateCoreAgentProjectTaskStatusRequest.
        :rtype: str
        """
        return self._agent_project_id

    @agent_project_id.setter
    def agent_project_id(self, agent_project_id):
        r"""Sets the agent_project_id of this UpdateCoreAgentProjectTaskStatusRequest.

        **参数解释**： 项目ID，用于唯一标识一个项目。可以通过AgentArts智能体运行时控制台的项目列表页或者项目列表接口（ListCoreAgentProjects）获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件`^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`。 **默认取值**： 不涉及。

        :param agent_project_id: The agent_project_id of this UpdateCoreAgentProjectTaskStatusRequest.
        :type agent_project_id: str
        """
        self._agent_project_id = agent_project_id

    @property
    def task_id(self):
        r"""Gets the task_id of this UpdateCoreAgentProjectTaskStatusRequest.

        **参数解释**： 任务ID，用于唯一标识一个项目任务。可以通过AgentArts智能体运行时控制台或者项目查询接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件`^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`。 **默认取值**： 不涉及。

        :return: The task_id of this UpdateCoreAgentProjectTaskStatusRequest.
        :rtype: str
        """
        return self._task_id

    @task_id.setter
    def task_id(self, task_id):
        r"""Sets the task_id of this UpdateCoreAgentProjectTaskStatusRequest.

        **参数解释**： 任务ID，用于唯一标识一个项目任务。可以通过AgentArts智能体运行时控制台或者项目查询接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件`^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`。 **默认取值**： 不涉及。

        :param task_id: The task_id of this UpdateCoreAgentProjectTaskStatusRequest.
        :type task_id: str
        """
        self._task_id = task_id

    @property
    def body(self):
        r"""Gets the body of this UpdateCoreAgentProjectTaskStatusRequest.

        :return: The body of this UpdateCoreAgentProjectTaskStatusRequest.
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreAgentProjectTaskStatusRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateCoreAgentProjectTaskStatusRequest.

        :param body: The body of this UpdateCoreAgentProjectTaskStatusRequest.
        :type body: :class:`huaweicloudsdkagentarts.v1.UpdateCoreAgentProjectTaskStatusRequestBody`
        """
        self._body = body

    def to_dict(self):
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
        if not isinstance(other, UpdateCoreAgentProjectTaskStatusRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
