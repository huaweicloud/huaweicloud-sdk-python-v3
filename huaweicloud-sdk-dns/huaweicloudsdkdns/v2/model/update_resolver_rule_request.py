# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateResolverRuleRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'resolverrule_id': 'str',
        'body': 'UpdateResolverRuleRequestBody'
    }

    attribute_map = {
        'resolverrule_id': 'resolverrule_id',
        'body': 'body'
    }

    def __init__(self, resolverrule_id=None, body=None):
        r"""UpdateResolverRuleRequest

        The model defined in huaweicloud sdk

        :param resolverrule_id: **参数解释：** 转发规则ID。 获取方式：通过查询解析器转发规则列表（ListResolverRules）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type resolverrule_id: str
        :param body: Body of the UpdateResolverRuleRequest
        :type body: :class:`huaweicloudsdkdns.v2.UpdateResolverRuleRequestBody`
        """
        
        

        self._resolverrule_id = None
        self._body = None
        self.discriminator = None

        self.resolverrule_id = resolverrule_id
        if body is not None:
            self.body = body

    @property
    def resolverrule_id(self):
        r"""Gets the resolverrule_id of this UpdateResolverRuleRequest.

        **参数解释：** 转发规则ID。 获取方式：通过查询解析器转发规则列表（ListResolverRules）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The resolverrule_id of this UpdateResolverRuleRequest.
        :rtype: str
        """
        return self._resolverrule_id

    @resolverrule_id.setter
    def resolverrule_id(self, resolverrule_id):
        r"""Sets the resolverrule_id of this UpdateResolverRuleRequest.

        **参数解释：** 转发规则ID。 获取方式：通过查询解析器转发规则列表（ListResolverRules）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param resolverrule_id: The resolverrule_id of this UpdateResolverRuleRequest.
        :type resolverrule_id: str
        """
        self._resolverrule_id = resolverrule_id

    @property
    def body(self):
        r"""Gets the body of this UpdateResolverRuleRequest.

        :return: The body of this UpdateResolverRuleRequest.
        :rtype: :class:`huaweicloudsdkdns.v2.UpdateResolverRuleRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateResolverRuleRequest.

        :param body: The body of this UpdateResolverRuleRequest.
        :type body: :class:`huaweicloudsdkdns.v2.UpdateResolverRuleRequestBody`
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
        if not isinstance(other, UpdateResolverRuleRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
