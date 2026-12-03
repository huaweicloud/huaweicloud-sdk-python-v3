# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreEnvironmentAgentBinding:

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
        'agent_name': 'str'
    }

    attribute_map = {
        'agent_id': 'agent_id',
        'agent_name': 'agent_name'
    }

    def __init__(self, agent_id=None, agent_name=None):
        r"""CoreEnvironmentAgentBinding

        The model defined in huaweicloud sdk

        :param agent_id: **参数解释**： 关联的智能体ID，用于唯一标识一个智能体实例。具体参见查询智能体列表。 **取值范围**： 长度为0-128个字符。
        :type agent_id: str
        :param agent_name: **参数解释**： 关联的智能体名称。 **取值范围**： 长度为0-64个字符。
        :type agent_name: str
        """
        
        

        self._agent_id = None
        self._agent_name = None
        self.discriminator = None

        self.agent_id = agent_id
        self.agent_name = agent_name

    @property
    def agent_id(self):
        r"""Gets the agent_id of this CoreEnvironmentAgentBinding.

        **参数解释**： 关联的智能体ID，用于唯一标识一个智能体实例。具体参见查询智能体列表。 **取值范围**： 长度为0-128个字符。

        :return: The agent_id of this CoreEnvironmentAgentBinding.
        :rtype: str
        """
        return self._agent_id

    @agent_id.setter
    def agent_id(self, agent_id):
        r"""Sets the agent_id of this CoreEnvironmentAgentBinding.

        **参数解释**： 关联的智能体ID，用于唯一标识一个智能体实例。具体参见查询智能体列表。 **取值范围**： 长度为0-128个字符。

        :param agent_id: The agent_id of this CoreEnvironmentAgentBinding.
        :type agent_id: str
        """
        self._agent_id = agent_id

    @property
    def agent_name(self):
        r"""Gets the agent_name of this CoreEnvironmentAgentBinding.

        **参数解释**： 关联的智能体名称。 **取值范围**： 长度为0-64个字符。

        :return: The agent_name of this CoreEnvironmentAgentBinding.
        :rtype: str
        """
        return self._agent_name

    @agent_name.setter
    def agent_name(self, agent_name):
        r"""Sets the agent_name of this CoreEnvironmentAgentBinding.

        **参数解释**： 关联的智能体名称。 **取值范围**： 长度为0-64个字符。

        :param agent_name: The agent_name of this CoreEnvironmentAgentBinding.
        :type agent_name: str
        """
        self._agent_name = agent_name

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
        if not isinstance(other, CoreEnvironmentAgentBinding):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
