# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListServiceEventMetaRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'language': 'str',
        'namespace': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'language': 'language',
        'namespace': 'namespace',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, language=None, namespace=None, offset=None, limit=None):
        r"""ListServiceEventMetaRequest

        The model defined in huaweicloud sdk

        :param language: **参数解释** 语种。 **约束限制** 不涉及。 **取值范围** - zh-cn：中文简体 - en-us：英语 - pt-br：葡萄牙语 - es-us：西班牙语 **默认取值** 不涉及
        :type language: str
        :param namespace: **参数解释** 云服务命名空间。 **约束限制** 不涉及。 **取值范围** 长度范围[3,32]，以字母开头，中间用\&quot;.\&quot;分隔，分隔后每部分以字母开头，由字母、数字、下划线组成。 **默认取值** 不涉及
        :type namespace: str
        :param offset: **参数解释** 分页偏移量。 **约束限制** 不涉及。 **取值范围** 最小值0，最大值999999999。 **默认取值** 0
        :type offset: int
        :param limit: **参数解释** 分页大小。 **约束限制** 不涉及。 **取值范围** 在[1,2000]区间内。 **默认取值** 1000
        :type limit: int
        """
        
        

        self._language = None
        self._namespace = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        self.language = language
        if namespace is not None:
            self.namespace = namespace
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def language(self):
        r"""Gets the language of this ListServiceEventMetaRequest.

        **参数解释** 语种。 **约束限制** 不涉及。 **取值范围** - zh-cn：中文简体 - en-us：英语 - pt-br：葡萄牙语 - es-us：西班牙语 **默认取值** 不涉及

        :return: The language of this ListServiceEventMetaRequest.
        :rtype: str
        """
        return self._language

    @language.setter
    def language(self, language):
        r"""Sets the language of this ListServiceEventMetaRequest.

        **参数解释** 语种。 **约束限制** 不涉及。 **取值范围** - zh-cn：中文简体 - en-us：英语 - pt-br：葡萄牙语 - es-us：西班牙语 **默认取值** 不涉及

        :param language: The language of this ListServiceEventMetaRequest.
        :type language: str
        """
        self._language = language

    @property
    def namespace(self):
        r"""Gets the namespace of this ListServiceEventMetaRequest.

        **参数解释** 云服务命名空间。 **约束限制** 不涉及。 **取值范围** 长度范围[3,32]，以字母开头，中间用\".\"分隔，分隔后每部分以字母开头，由字母、数字、下划线组成。 **默认取值** 不涉及

        :return: The namespace of this ListServiceEventMetaRequest.
        :rtype: str
        """
        return self._namespace

    @namespace.setter
    def namespace(self, namespace):
        r"""Sets the namespace of this ListServiceEventMetaRequest.

        **参数解释** 云服务命名空间。 **约束限制** 不涉及。 **取值范围** 长度范围[3,32]，以字母开头，中间用\".\"分隔，分隔后每部分以字母开头，由字母、数字、下划线组成。 **默认取值** 不涉及

        :param namespace: The namespace of this ListServiceEventMetaRequest.
        :type namespace: str
        """
        self._namespace = namespace

    @property
    def offset(self):
        r"""Gets the offset of this ListServiceEventMetaRequest.

        **参数解释** 分页偏移量。 **约束限制** 不涉及。 **取值范围** 最小值0，最大值999999999。 **默认取值** 0

        :return: The offset of this ListServiceEventMetaRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListServiceEventMetaRequest.

        **参数解释** 分页偏移量。 **约束限制** 不涉及。 **取值范围** 最小值0，最大值999999999。 **默认取值** 0

        :param offset: The offset of this ListServiceEventMetaRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListServiceEventMetaRequest.

        **参数解释** 分页大小。 **约束限制** 不涉及。 **取值范围** 在[1,2000]区间内。 **默认取值** 1000

        :return: The limit of this ListServiceEventMetaRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListServiceEventMetaRequest.

        **参数解释** 分页大小。 **约束限制** 不涉及。 **取值范围** 在[1,2000]区间内。 **默认取值** 1000

        :param limit: The limit of this ListServiceEventMetaRequest.
        :type limit: int
        """
        self._limit = limit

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
        if not isinstance(other, ListServiceEventMetaRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
