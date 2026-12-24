# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreAgentProjectTaskRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'description': 'str',
        'metadata': 'dict(str, str)'
    }

    attribute_map = {
        'name': 'name',
        'description': 'description',
        'metadata': 'metadata'
    }

    def __init__(self, name=None, description=None, metadata=None):
        r"""CreateCoreAgentProjectTaskRequestBody

        The model defined in huaweicloud sdk

        :param name: 任务名称，支持中文，必填。
        :type name: str
        :param description: 任务描述（下发给 Coordinator 的任务指令），必填。
        :type description: str
        :param metadata: 调用方自定义的键值对，用于记录任务来源/上下文（如来源 agent、channel、topic、外部任务 ID）；平台不解释键值含义，创建后不可修改。键 1-64 字符，值 0-1024 字符，最多 20 对。
        :type metadata: dict(str, str)
        """
        
        

        self._name = None
        self._description = None
        self._metadata = None
        self.discriminator = None

        self.name = name
        self.description = description
        if metadata is not None:
            self.metadata = metadata

    @property
    def name(self):
        r"""Gets the name of this CreateCoreAgentProjectTaskRequestBody.

        任务名称，支持中文，必填。

        :return: The name of this CreateCoreAgentProjectTaskRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateCoreAgentProjectTaskRequestBody.

        任务名称，支持中文，必填。

        :param name: The name of this CreateCoreAgentProjectTaskRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this CreateCoreAgentProjectTaskRequestBody.

        任务描述（下发给 Coordinator 的任务指令），必填。

        :return: The description of this CreateCoreAgentProjectTaskRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateCoreAgentProjectTaskRequestBody.

        任务描述（下发给 Coordinator 的任务指令），必填。

        :param description: The description of this CreateCoreAgentProjectTaskRequestBody.
        :type description: str
        """
        self._description = description

    @property
    def metadata(self):
        r"""Gets the metadata of this CreateCoreAgentProjectTaskRequestBody.

        调用方自定义的键值对，用于记录任务来源/上下文（如来源 agent、channel、topic、外部任务 ID）；平台不解释键值含义，创建后不可修改。键 1-64 字符，值 0-1024 字符，最多 20 对。

        :return: The metadata of this CreateCoreAgentProjectTaskRequestBody.
        :rtype: dict(str, str)
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this CreateCoreAgentProjectTaskRequestBody.

        调用方自定义的键值对，用于记录任务来源/上下文（如来源 agent、channel、topic、外部任务 ID）；平台不解释键值含义，创建后不可修改。键 1-64 字符，值 0-1024 字符，最多 20 对。

        :param metadata: The metadata of this CreateCoreAgentProjectTaskRequestBody.
        :type metadata: dict(str, str)
        """
        self._metadata = metadata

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
        if not isinstance(other, CreateCoreAgentProjectTaskRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
