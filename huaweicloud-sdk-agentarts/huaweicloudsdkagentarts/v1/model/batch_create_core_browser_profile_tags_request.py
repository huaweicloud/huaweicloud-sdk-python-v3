# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchCreateCoreBrowserProfileTagsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'profile_id': 'str',
        'body': 'BatchCreateCoreBrowserProfileTagsRequestBody'
    }

    attribute_map = {
        'profile_id': 'profile_id',
        'body': 'body'
    }

    def __init__(self, profile_id=None, body=None):
        r"""BatchCreateCoreBrowserProfileTagsRequest

        The model defined in huaweicloud sdk

        :param profile_id: **参数解释：** 浏览器配置ID，可通过查询浏览器配置列表接口获取。 **约束限制：** 必须为有效的UUID格式。 **取值范围：** 符合UUID正则^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$的36位字符串。 **默认取值：** 不涉及。
        :type profile_id: str
        :param body: Body of the BatchCreateCoreBrowserProfileTagsRequest
        :type body: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreBrowserProfileTagsRequestBody`
        """
        
        

        self._profile_id = None
        self._body = None
        self.discriminator = None

        self.profile_id = profile_id
        if body is not None:
            self.body = body

    @property
    def profile_id(self):
        r"""Gets the profile_id of this BatchCreateCoreBrowserProfileTagsRequest.

        **参数解释：** 浏览器配置ID，可通过查询浏览器配置列表接口获取。 **约束限制：** 必须为有效的UUID格式。 **取值范围：** 符合UUID正则^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$的36位字符串。 **默认取值：** 不涉及。

        :return: The profile_id of this BatchCreateCoreBrowserProfileTagsRequest.
        :rtype: str
        """
        return self._profile_id

    @profile_id.setter
    def profile_id(self, profile_id):
        r"""Sets the profile_id of this BatchCreateCoreBrowserProfileTagsRequest.

        **参数解释：** 浏览器配置ID，可通过查询浏览器配置列表接口获取。 **约束限制：** 必须为有效的UUID格式。 **取值范围：** 符合UUID正则^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$的36位字符串。 **默认取值：** 不涉及。

        :param profile_id: The profile_id of this BatchCreateCoreBrowserProfileTagsRequest.
        :type profile_id: str
        """
        self._profile_id = profile_id

    @property
    def body(self):
        r"""Gets the body of this BatchCreateCoreBrowserProfileTagsRequest.

        :return: The body of this BatchCreateCoreBrowserProfileTagsRequest.
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreBrowserProfileTagsRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this BatchCreateCoreBrowserProfileTagsRequest.

        :param body: The body of this BatchCreateCoreBrowserProfileTagsRequest.
        :type body: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreBrowserProfileTagsRequestBody`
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
        if not isinstance(other, BatchCreateCoreBrowserProfileTagsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
