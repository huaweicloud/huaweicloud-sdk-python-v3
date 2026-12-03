# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreAgentVersionRequest:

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
        'version': 'str'
    }

    attribute_map = {
        'agent_id': 'agent_id',
        'version': 'version'
    }

    def __init__(self, agent_id=None, version=None):
        r"""ShowCoreAgentVersionRequest

        The model defined in huaweicloud sdk

        :param agent_id: **参数解释**： 智能体ID，用于唯一标识一个智能体实例。获取方式：通过创建智能体接口返回的agent_id字段获取，或通过查询智能体列表接口获取，具体参见[查询智能体列表](ListCoreAgents.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type agent_id: str
        :param version: **参数解释**： 版本号。 **约束限制**： 不涉及。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。 **默认取值**： 不涉及。
        :type version: str
        """
        
        

        self._agent_id = None
        self._version = None
        self.discriminator = None

        self.agent_id = agent_id
        self.version = version

    @property
    def agent_id(self):
        r"""Gets the agent_id of this ShowCoreAgentVersionRequest.

        **参数解释**： 智能体ID，用于唯一标识一个智能体实例。获取方式：通过创建智能体接口返回的agent_id字段获取，或通过查询智能体列表接口获取，具体参见[查询智能体列表](ListCoreAgents.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The agent_id of this ShowCoreAgentVersionRequest.
        :rtype: str
        """
        return self._agent_id

    @agent_id.setter
    def agent_id(self, agent_id):
        r"""Sets the agent_id of this ShowCoreAgentVersionRequest.

        **参数解释**： 智能体ID，用于唯一标识一个智能体实例。获取方式：通过创建智能体接口返回的agent_id字段获取，或通过查询智能体列表接口获取，具体参见[查询智能体列表](ListCoreAgents.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param agent_id: The agent_id of this ShowCoreAgentVersionRequest.
        :type agent_id: str
        """
        self._agent_id = agent_id

    @property
    def version(self):
        r"""Gets the version of this ShowCoreAgentVersionRequest.

        **参数解释**： 版本号。 **约束限制**： 不涉及。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。 **默认取值**： 不涉及。

        :return: The version of this ShowCoreAgentVersionRequest.
        :rtype: str
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this ShowCoreAgentVersionRequest.

        **参数解释**： 版本号。 **约束限制**： 不涉及。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。 **默认取值**： 不涉及。

        :param version: The version of this ShowCoreAgentVersionRequest.
        :type version: str
        """
        self._version = version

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
        if not isinstance(other, ShowCoreAgentVersionRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
