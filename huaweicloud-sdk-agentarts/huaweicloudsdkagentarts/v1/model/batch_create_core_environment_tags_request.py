# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchCreateCoreEnvironmentTagsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'environment_id': 'str',
        'body': 'BatchCreateCoreEnvironmentTagsRequestBody'
    }

    attribute_map = {
        'environment_id': 'environment_id',
        'body': 'body'
    }

    def __init__(self, environment_id=None, body=None):
        r"""BatchCreateCoreEnvironmentTagsRequest

        The model defined in huaweicloud sdk

        :param environment_id: **参数解释**： 环境ID，用于唯一标识一个环境实例。获取方式：通过创建环境接口返回的environment_id字段获取，或通过查询环境列表接口获取，具体参见[查询环境列表](ListCoreEnvironments.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type environment_id: str
        :param body: Body of the BatchCreateCoreEnvironmentTagsRequest
        :type body: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreEnvironmentTagsRequestBody`
        """
        
        

        self._environment_id = None
        self._body = None
        self.discriminator = None

        self.environment_id = environment_id
        if body is not None:
            self.body = body

    @property
    def environment_id(self):
        r"""Gets the environment_id of this BatchCreateCoreEnvironmentTagsRequest.

        **参数解释**： 环境ID，用于唯一标识一个环境实例。获取方式：通过创建环境接口返回的environment_id字段获取，或通过查询环境列表接口获取，具体参见[查询环境列表](ListCoreEnvironments.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The environment_id of this BatchCreateCoreEnvironmentTagsRequest.
        :rtype: str
        """
        return self._environment_id

    @environment_id.setter
    def environment_id(self, environment_id):
        r"""Sets the environment_id of this BatchCreateCoreEnvironmentTagsRequest.

        **参数解释**： 环境ID，用于唯一标识一个环境实例。获取方式：通过创建环境接口返回的environment_id字段获取，或通过查询环境列表接口获取，具体参见[查询环境列表](ListCoreEnvironments.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param environment_id: The environment_id of this BatchCreateCoreEnvironmentTagsRequest.
        :type environment_id: str
        """
        self._environment_id = environment_id

    @property
    def body(self):
        r"""Gets the body of this BatchCreateCoreEnvironmentTagsRequest.

        :return: The body of this BatchCreateCoreEnvironmentTagsRequest.
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreEnvironmentTagsRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this BatchCreateCoreEnvironmentTagsRequest.

        :param body: The body of this BatchCreateCoreEnvironmentTagsRequest.
        :type body: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreEnvironmentTagsRequestBody`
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
        if not isinstance(other, BatchCreateCoreEnvironmentTagsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
