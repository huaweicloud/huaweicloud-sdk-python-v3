# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentProjectBoundAgentItem:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'agent_id': 'str',
        'name': 'str',
        'environment_id': 'str',
        'agent_gateway_id': 'str',
        'description': 'str',
        'harness': 'str',
        'model': 'list[CoreAgentProjectModelConfig]',
        'latest_version': 'str',
        'created_at': 'datetime',
        'updated_at': 'datetime',
        'tags': 'list[CoreRunTagItemResp]',
        'is_coordinator': 'bool'
    }

    attribute_map = {
        'agent_id': 'agent_id',
        'name': 'name',
        'environment_id': 'environment_id',
        'agent_gateway_id': 'agent_gateway_id',
        'description': 'description',
        'harness': 'harness',
        'model': 'model',
        'latest_version': 'latest_version',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'tags': 'tags',
        'is_coordinator': 'is_coordinator'
    }

    def __init__(self, agent_id=None, name=None, environment_id=None, agent_gateway_id=None, description=None, harness=None, model=None, latest_version=None, created_at=None, updated_at=None, tags=None, is_coordinator=None):
        r"""CoreAgentProjectBoundAgentItem

        The model defined in huaweicloud sdk

        :param agent_id: **参数解释**： 智能体ID。 **取值范围**： 标准UUID格式，长度为36个字符。 
        :type agent_id: str
        :param name: **参数解释**： 智能体名称。 **取值范围**： 不涉及。 
        :type name: str
        :param environment_id: **参数解释**： 智能体所属环境ID。 **取值范围**： 标准UUID格式。 
        :type environment_id: str
        :param agent_gateway_id: **参数解释**： 智能体网关ID。 **取值范围**： 标准UUID格式。 
        :type agent_gateway_id: str
        :param description: **参数解释**： 智能体描述。 **取值范围**： 不涉及。 
        :type description: str
        :param harness: **参数解释**： 智能体运行框架标识。 **取值范围**： 不涉及。 
        :type harness: str
        :param model: **参数解释**： 模型配置列表。 **取值范围**： 不涉及。 
        :type model: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectModelConfig`]
        :param latest_version: **参数解释**： 最新版本号。 **取值范围**： 不涉及。 
        :type latest_version: str
        :param created_at: **参数解释**： 创建时间。 **取值范围**： UTC时间，格式yyyy-MM-dd&#39;T&#39;HH:mm:ss&#39;Z&#39;。 
        :type created_at: datetime
        :param updated_at: **参数解释**： 最近更新时间。 **取值范围**： UTC时间，格式yyyy-MM-dd&#39;T&#39;HH:mm:ss&#39;Z&#39;。 
        :type updated_at: datetime
        :param tags: **参数解释**： 用户标签列表（不含系统标签）。 **取值范围**： 不涉及。 
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagItemResp`]
        :param is_coordinator: **参数解释**： 是否主智能体。与项目coordinator_agent_id一致的绑定，is_coordinator为true，其余为false（项目未设置主智能体时全部为false）。项目内至多一个true。 **取值范围**： true或false。 
        :type is_coordinator: bool
        """
        
        

        self._agent_id = None
        self._name = None
        self._environment_id = None
        self._agent_gateway_id = None
        self._description = None
        self._harness = None
        self._model = None
        self._latest_version = None
        self._created_at = None
        self._updated_at = None
        self._tags = None
        self._is_coordinator = None
        self.discriminator = None

        self.agent_id = agent_id
        self.name = name
        if environment_id is not None:
            self.environment_id = environment_id
        if agent_gateway_id is not None:
            self.agent_gateway_id = agent_gateway_id
        if description is not None:
            self.description = description
        if harness is not None:
            self.harness = harness
        if model is not None:
            self.model = model
        if latest_version is not None:
            self.latest_version = latest_version
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if tags is not None:
            self.tags = tags
        self.is_coordinator = is_coordinator

    @property
    def agent_id(self):
        r"""Gets the agent_id of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体ID。 **取值范围**： 标准UUID格式，长度为36个字符。 

        :return: The agent_id of this CoreAgentProjectBoundAgentItem.
        :rtype: str
        """
        return self._agent_id

    @agent_id.setter
    def agent_id(self, agent_id):
        r"""Sets the agent_id of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体ID。 **取值范围**： 标准UUID格式，长度为36个字符。 

        :param agent_id: The agent_id of this CoreAgentProjectBoundAgentItem.
        :type agent_id: str
        """
        self._agent_id = agent_id

    @property
    def name(self):
        r"""Gets the name of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体名称。 **取值范围**： 不涉及。 

        :return: The name of this CoreAgentProjectBoundAgentItem.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体名称。 **取值范围**： 不涉及。 

        :param name: The name of this CoreAgentProjectBoundAgentItem.
        :type name: str
        """
        self._name = name

    @property
    def environment_id(self):
        r"""Gets the environment_id of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体所属环境ID。 **取值范围**： 标准UUID格式。 

        :return: The environment_id of this CoreAgentProjectBoundAgentItem.
        :rtype: str
        """
        return self._environment_id

    @environment_id.setter
    def environment_id(self, environment_id):
        r"""Sets the environment_id of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体所属环境ID。 **取值范围**： 标准UUID格式。 

        :param environment_id: The environment_id of this CoreAgentProjectBoundAgentItem.
        :type environment_id: str
        """
        self._environment_id = environment_id

    @property
    def agent_gateway_id(self):
        r"""Gets the agent_gateway_id of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体网关ID。 **取值范围**： 标准UUID格式。 

        :return: The agent_gateway_id of this CoreAgentProjectBoundAgentItem.
        :rtype: str
        """
        return self._agent_gateway_id

    @agent_gateway_id.setter
    def agent_gateway_id(self, agent_gateway_id):
        r"""Sets the agent_gateway_id of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体网关ID。 **取值范围**： 标准UUID格式。 

        :param agent_gateway_id: The agent_gateway_id of this CoreAgentProjectBoundAgentItem.
        :type agent_gateway_id: str
        """
        self._agent_gateway_id = agent_gateway_id

    @property
    def description(self):
        r"""Gets the description of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体描述。 **取值范围**： 不涉及。 

        :return: The description of this CoreAgentProjectBoundAgentItem.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体描述。 **取值范围**： 不涉及。 

        :param description: The description of this CoreAgentProjectBoundAgentItem.
        :type description: str
        """
        self._description = description

    @property
    def harness(self):
        r"""Gets the harness of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体运行框架标识。 **取值范围**： 不涉及。 

        :return: The harness of this CoreAgentProjectBoundAgentItem.
        :rtype: str
        """
        return self._harness

    @harness.setter
    def harness(self, harness):
        r"""Sets the harness of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 智能体运行框架标识。 **取值范围**： 不涉及。 

        :param harness: The harness of this CoreAgentProjectBoundAgentItem.
        :type harness: str
        """
        self._harness = harness

    @property
    def model(self):
        r"""Gets the model of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 模型配置列表。 **取值范围**： 不涉及。 

        :return: The model of this CoreAgentProjectBoundAgentItem.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectModelConfig`]
        """
        return self._model

    @model.setter
    def model(self, model):
        r"""Sets the model of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 模型配置列表。 **取值范围**： 不涉及。 

        :param model: The model of this CoreAgentProjectBoundAgentItem.
        :type model: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectModelConfig`]
        """
        self._model = model

    @property
    def latest_version(self):
        r"""Gets the latest_version of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 最新版本号。 **取值范围**： 不涉及。 

        :return: The latest_version of this CoreAgentProjectBoundAgentItem.
        :rtype: str
        """
        return self._latest_version

    @latest_version.setter
    def latest_version(self, latest_version):
        r"""Sets the latest_version of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 最新版本号。 **取值范围**： 不涉及。 

        :param latest_version: The latest_version of this CoreAgentProjectBoundAgentItem.
        :type latest_version: str
        """
        self._latest_version = latest_version

    @property
    def created_at(self):
        r"""Gets the created_at of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 创建时间。 **取值范围**： UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。 

        :return: The created_at of this CoreAgentProjectBoundAgentItem.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 创建时间。 **取值范围**： UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。 

        :param created_at: The created_at of this CoreAgentProjectBoundAgentItem.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 最近更新时间。 **取值范围**： UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。 

        :return: The updated_at of this CoreAgentProjectBoundAgentItem.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 最近更新时间。 **取值范围**： UTC时间，格式yyyy-MM-dd'T'HH:mm:ss'Z'。 

        :param updated_at: The updated_at of this CoreAgentProjectBoundAgentItem.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def tags(self):
        r"""Gets the tags of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 用户标签列表（不含系统标签）。 **取值范围**： 不涉及。 

        :return: The tags of this CoreAgentProjectBoundAgentItem.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagItemResp`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 用户标签列表（不含系统标签）。 **取值范围**： 不涉及。 

        :param tags: The tags of this CoreAgentProjectBoundAgentItem.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagItemResp`]
        """
        self._tags = tags

    @property
    def is_coordinator(self):
        r"""Gets the is_coordinator of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 是否主智能体。与项目coordinator_agent_id一致的绑定，is_coordinator为true，其余为false（项目未设置主智能体时全部为false）。项目内至多一个true。 **取值范围**： true或false。 

        :return: The is_coordinator of this CoreAgentProjectBoundAgentItem.
        :rtype: bool
        """
        return self._is_coordinator

    @is_coordinator.setter
    def is_coordinator(self, is_coordinator):
        r"""Sets the is_coordinator of this CoreAgentProjectBoundAgentItem.

        **参数解释**： 是否主智能体。与项目coordinator_agent_id一致的绑定，is_coordinator为true，其余为false（项目未设置主智能体时全部为false）。项目内至多一个true。 **取值范围**： true或false。 

        :param is_coordinator: The is_coordinator of this CoreAgentProjectBoundAgentItem.
        :type is_coordinator: bool
        """
        self._is_coordinator = is_coordinator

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
        if not isinstance(other, CoreAgentProjectBoundAgentItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
