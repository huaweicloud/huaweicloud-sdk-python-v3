# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreAgentProjectResponse(SdkResponse):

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
        'name': 'str',
        'description': 'str',
        'tags': 'list[CoreRunTagItemResp]',
        'created_at': 'datetime',
        'updated_at': 'datetime',
        'agents': 'list[CoreAgentProjectBoundAgentItem]',
        'registry_id': 'str',
        'coordinator_agent_id': 'str',
        'knowledge_base_ids': 'list[str]',
        'memory_ids': 'list[str]'
    }

    attribute_map = {
        'agent_project_id': 'agent_project_id',
        'name': 'name',
        'description': 'description',
        'tags': 'tags',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'agents': 'agents',
        'registry_id': 'registry_id',
        'coordinator_agent_id': 'coordinator_agent_id',
        'knowledge_base_ids': 'knowledge_base_ids',
        'memory_ids': 'memory_ids'
    }

    def __init__(self, agent_project_id=None, name=None, description=None, tags=None, created_at=None, updated_at=None, agents=None, registry_id=None, coordinator_agent_id=None, knowledge_base_ids=None, memory_ids=None):
        r"""ShowCoreAgentProjectResponse

        The model defined in huaweicloud sdk

        :param agent_project_id: **参数解释**： 项目ID，创建时由服务端生成。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式（8-4-4-4-12，由连字符分隔），长度为36个字符。 **默认取值**： 不涉及。 
        :type agent_project_id: str
        :param name: **参数解释**： 项目名称，当前租户内唯一。 **约束限制**： 不能包含半角冒号(:)。 **取值范围**： 长度为1-48个字符，支持中文。 **默认取值**： 不涉及。 
        :type name: str
        :param description: **参数解释**： 项目描述。 **约束限制**： 不涉及。 **取值范围**： 长度为0-1000个字符。 **默认取值**： 不涉及。 
        :type description: str
        :param tags: **参数解释**： 用户标签列表（不含系统标签）。 **约束限制**： 元素个数为0-20个。 **取值范围**： 不涉及。 **默认取值**： 不涉及。 
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagItemResp`]
        :param created_at: **参数解释**： 创建时间。 **约束限制**： 不涉及。 **取值范围**： UTC时间，格式yyyy-MM-dd&#39;T&#39;HH:mm:ss&#39;Z&#39;。 **默认取值**： 不涉及。 
        :type created_at: datetime
        :param updated_at: **参数解释**： 最近更新时间。 **约束限制**： 不涉及。 **取值范围**： UTC时间，格式yyyy-MM-dd&#39;T&#39;HH:mm:ss&#39;Z&#39;。 **默认取值**： 不涉及。 
        :type updated_at: datetime
        :param agents: **参数解释**： 项目已绑定的全部智能体详情，字段与已绑定智能体列表接口一致，含is_coordinator主智能体标识。按绑定时间倒序排列，时间相同时按ID升序；仅返回智能体本体仍存在的绑定，可见范围与已绑定智能体列表接口一致。is_coordinator与coordinator_agent_id取值一致，同一响应内恰有一个条目为true（未设置主智能体时全部为false）。 **约束限制**： 不涉及。 **取值范围**： 元素为已绑定智能体列表项；无绑定时为空数组。 **默认取值**： 不涉及。 
        :type agents: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectBoundAgentItem`]
        :param registry_id: **参数解释**： 项目关联的注册表ID（项目至多关联一个注册表），创建时必填，创建后可经PUT更新修改。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式；未设置时不返回该字段。 **默认取值**： 不涉及。 
        :type registry_id: str
        :param coordinator_agent_id: **参数解释**： 项目主智能体（coordinator）ID（项目内至多一个，由项目单列标识；仅当指向的智能体本体仍存在时返回）。创建响应在请求指定主智能体时返回该字段；详情、更新与PATCH响应中，该字段与agents条目的is_coordinator标识保持一致。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式；未设置主智能体或主智能体已删除时不返回该字段。 **默认取值**： 不涉及。 
        :type coordinator_agent_id: str
        :param knowledge_base_ids: **参数解释**： 项目关联的全部知识库ID（规范化小写，按ID升序）。 **约束限制**： 不涉及。 **取值范围**： 元素为标准UUID格式；无关联时为空数组。 **默认取值**： 不涉及。 
        :type knowledge_base_ids: list[str]
        :param memory_ids: **参数解释**： 项目关联的全部记忆库ID（memory-core space_id），按关联时间倒序排列，时间相同时按ID升序，排序规则与记忆库关联列表接口一致。 **约束限制**： 项目与记忆库1:1，至多1个元素。 **取值范围**： 元素为标准UUID格式；无关联时为空数组。 **默认取值**： 不涉及。 
        :type memory_ids: list[str]
        """
        
        super().__init__()

        self._agent_project_id = None
        self._name = None
        self._description = None
        self._tags = None
        self._created_at = None
        self._updated_at = None
        self._agents = None
        self._registry_id = None
        self._coordinator_agent_id = None
        self._knowledge_base_ids = None
        self._memory_ids = None
        self.discriminator = None

        if agent_project_id is not None:
            self.agent_project_id = agent_project_id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if tags is not None:
            self.tags = tags
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if agents is not None:
            self.agents = agents
        if registry_id is not None:
            self.registry_id = registry_id
        if coordinator_agent_id is not None:
            self.coordinator_agent_id = coordinator_agent_id
        if knowledge_base_ids is not None:
            self.knowledge_base_ids = knowledge_base_ids
        if memory_ids is not None:
            self.memory_ids = memory_ids

    @property
    def agent_project_id(self):
        r"""Gets the agent_project_id of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目ID，创建时由服务端生成。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式（8-4-4-4-12，由连字符分隔），长度为36个字符。 **默认取值**： 不涉及。 

        :return: The agent_project_id of this ShowCoreAgentProjectResponse.
        :rtype: str
        """
        return self._agent_project_id

    @agent_project_id.setter
    def agent_project_id(self, agent_project_id):
        r"""Sets the agent_project_id of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目ID，创建时由服务端生成。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式（8-4-4-4-12，由连字符分隔），长度为36个字符。 **默认取值**： 不涉及。 

        :param agent_project_id: The agent_project_id of this ShowCoreAgentProjectResponse.
        :type agent_project_id: str
        """
        self._agent_project_id = agent_project_id

    @property
    def name(self):
        r"""Gets the name of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目名称，当前租户内唯一。 **约束限制**： 不能包含半角冒号(:)。 **取值范围**： 长度为1-48个字符，支持中文。 **默认取值**： 不涉及。 

        :return: The name of this ShowCoreAgentProjectResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目名称，当前租户内唯一。 **约束限制**： 不能包含半角冒号(:)。 **取值范围**： 长度为1-48个字符，支持中文。 **默认取值**： 不涉及。 

        :param name: The name of this ShowCoreAgentProjectResponse.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目描述。 **约束限制**： 不涉及。 **取值范围**： 长度为0-1000个字符。 **默认取值**： 不涉及。 

        :return: The description of this ShowCoreAgentProjectResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目描述。 **约束限制**： 不涉及。 **取值范围**： 长度为0-1000个字符。 **默认取值**： 不涉及。 

        :param description: The description of this ShowCoreAgentProjectResponse.
        :type description: str
        """
        self._description = description

    @property
    def tags(self):
        r"""Gets the tags of this ShowCoreAgentProjectResponse.

        **参数解释**： 用户标签列表（不含系统标签）。 **约束限制**： 元素个数为0-20个。 **取值范围**： 不涉及。 **默认取值**： 不涉及。 

        :return: The tags of this ShowCoreAgentProjectResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagItemResp`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowCoreAgentProjectResponse.

        **参数解释**： 用户标签列表（不含系统标签）。 **约束限制**： 元素个数为0-20个。 **取值范围**： 不涉及。 **默认取值**： 不涉及。 

        :param tags: The tags of this ShowCoreAgentProjectResponse.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagItemResp`]
        """
        self._tags = tags

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowCoreAgentProjectResponse.

        **参数解释**： 创建时间。 **约束限制**： 不涉及。 **取值范围**： UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。 **默认取值**： 不涉及。 

        :return: The created_at of this ShowCoreAgentProjectResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowCoreAgentProjectResponse.

        **参数解释**： 创建时间。 **约束限制**： 不涉及。 **取值范围**： UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。 **默认取值**： 不涉及。 

        :param created_at: The created_at of this ShowCoreAgentProjectResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowCoreAgentProjectResponse.

        **参数解释**： 最近更新时间。 **约束限制**： 不涉及。 **取值范围**： UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。 **默认取值**： 不涉及。 

        :return: The updated_at of this ShowCoreAgentProjectResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowCoreAgentProjectResponse.

        **参数解释**： 最近更新时间。 **约束限制**： 不涉及。 **取值范围**： UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。 **默认取值**： 不涉及。 

        :param updated_at: The updated_at of this ShowCoreAgentProjectResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def agents(self):
        r"""Gets the agents of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目已绑定的全部智能体详情，字段与已绑定智能体列表接口一致，含is_coordinator主智能体标识。按绑定时间倒序排列，时间相同时按ID升序；仅返回智能体本体仍存在的绑定，可见范围与已绑定智能体列表接口一致。is_coordinator与coordinator_agent_id取值一致，同一响应内恰有一个条目为true（未设置主智能体时全部为false）。 **约束限制**： 不涉及。 **取值范围**： 元素为已绑定智能体列表项；无绑定时为空数组。 **默认取值**： 不涉及。 

        :return: The agents of this ShowCoreAgentProjectResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectBoundAgentItem`]
        """
        return self._agents

    @agents.setter
    def agents(self, agents):
        r"""Sets the agents of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目已绑定的全部智能体详情，字段与已绑定智能体列表接口一致，含is_coordinator主智能体标识。按绑定时间倒序排列，时间相同时按ID升序；仅返回智能体本体仍存在的绑定，可见范围与已绑定智能体列表接口一致。is_coordinator与coordinator_agent_id取值一致，同一响应内恰有一个条目为true（未设置主智能体时全部为false）。 **约束限制**： 不涉及。 **取值范围**： 元素为已绑定智能体列表项；无绑定时为空数组。 **默认取值**： 不涉及。 

        :param agents: The agents of this ShowCoreAgentProjectResponse.
        :type agents: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectBoundAgentItem`]
        """
        self._agents = agents

    @property
    def registry_id(self):
        r"""Gets the registry_id of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目关联的注册表ID（项目至多关联一个注册表），创建时必填，创建后可经PUT更新修改。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式；未设置时不返回该字段。 **默认取值**： 不涉及。 

        :return: The registry_id of this ShowCoreAgentProjectResponse.
        :rtype: str
        """
        return self._registry_id

    @registry_id.setter
    def registry_id(self, registry_id):
        r"""Sets the registry_id of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目关联的注册表ID（项目至多关联一个注册表），创建时必填，创建后可经PUT更新修改。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式；未设置时不返回该字段。 **默认取值**： 不涉及。 

        :param registry_id: The registry_id of this ShowCoreAgentProjectResponse.
        :type registry_id: str
        """
        self._registry_id = registry_id

    @property
    def coordinator_agent_id(self):
        r"""Gets the coordinator_agent_id of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目主智能体（coordinator）ID（项目内至多一个，由项目单列标识；仅当指向的智能体本体仍存在时返回）。创建响应在请求指定主智能体时返回该字段；详情、更新与PATCH响应中，该字段与agents条目的is_coordinator标识保持一致。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式；未设置主智能体或主智能体已删除时不返回该字段。 **默认取值**： 不涉及。 

        :return: The coordinator_agent_id of this ShowCoreAgentProjectResponse.
        :rtype: str
        """
        return self._coordinator_agent_id

    @coordinator_agent_id.setter
    def coordinator_agent_id(self, coordinator_agent_id):
        r"""Sets the coordinator_agent_id of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目主智能体（coordinator）ID（项目内至多一个，由项目单列标识；仅当指向的智能体本体仍存在时返回）。创建响应在请求指定主智能体时返回该字段；详情、更新与PATCH响应中，该字段与agents条目的is_coordinator标识保持一致。 **约束限制**： 不涉及。 **取值范围**： 标准UUID格式；未设置主智能体或主智能体已删除时不返回该字段。 **默认取值**： 不涉及。 

        :param coordinator_agent_id: The coordinator_agent_id of this ShowCoreAgentProjectResponse.
        :type coordinator_agent_id: str
        """
        self._coordinator_agent_id = coordinator_agent_id

    @property
    def knowledge_base_ids(self):
        r"""Gets the knowledge_base_ids of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目关联的全部知识库ID（规范化小写，按ID升序）。 **约束限制**： 不涉及。 **取值范围**： 元素为标准UUID格式；无关联时为空数组。 **默认取值**： 不涉及。 

        :return: The knowledge_base_ids of this ShowCoreAgentProjectResponse.
        :rtype: list[str]
        """
        return self._knowledge_base_ids

    @knowledge_base_ids.setter
    def knowledge_base_ids(self, knowledge_base_ids):
        r"""Sets the knowledge_base_ids of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目关联的全部知识库ID（规范化小写，按ID升序）。 **约束限制**： 不涉及。 **取值范围**： 元素为标准UUID格式；无关联时为空数组。 **默认取值**： 不涉及。 

        :param knowledge_base_ids: The knowledge_base_ids of this ShowCoreAgentProjectResponse.
        :type knowledge_base_ids: list[str]
        """
        self._knowledge_base_ids = knowledge_base_ids

    @property
    def memory_ids(self):
        r"""Gets the memory_ids of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目关联的全部记忆库ID（memory-core space_id），按关联时间倒序排列，时间相同时按ID升序，排序规则与记忆库关联列表接口一致。 **约束限制**： 项目与记忆库1:1，至多1个元素。 **取值范围**： 元素为标准UUID格式；无关联时为空数组。 **默认取值**： 不涉及。 

        :return: The memory_ids of this ShowCoreAgentProjectResponse.
        :rtype: list[str]
        """
        return self._memory_ids

    @memory_ids.setter
    def memory_ids(self, memory_ids):
        r"""Sets the memory_ids of this ShowCoreAgentProjectResponse.

        **参数解释**： 项目关联的全部记忆库ID（memory-core space_id），按关联时间倒序排列，时间相同时按ID升序，排序规则与记忆库关联列表接口一致。 **约束限制**： 项目与记忆库1:1，至多1个元素。 **取值范围**： 元素为标准UUID格式；无关联时为空数组。 **默认取值**： 不涉及。 

        :param memory_ids: The memory_ids of this ShowCoreAgentProjectResponse.
        :type memory_ids: list[str]
        """
        self._memory_ids = memory_ids

    def to_dict(self):
        import warnings
        warnings.warn("ShowCoreAgentProjectResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowCoreAgentProjectResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
