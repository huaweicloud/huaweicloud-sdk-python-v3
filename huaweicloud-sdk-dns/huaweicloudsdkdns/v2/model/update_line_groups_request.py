# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateLineGroupsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'linegroup_id': 'str',
        'body': 'UpdateLineGroupsRequestBody'
    }

    attribute_map = {
        'linegroup_id': 'linegroup_id',
        'body': 'body'
    }

    def __init__(self, linegroup_id=None, body=None):
        r"""UpdateLineGroupsRequest

        The model defined in huaweicloud sdk

        :param linegroup_id: **参数解释：** 线路分组ID。 获取方式：通过查询线路分组列表（ListLineGroups）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type linegroup_id: str
        :param body: Body of the UpdateLineGroupsRequest
        :type body: :class:`huaweicloudsdkdns.v2.UpdateLineGroupsRequestBody`
        """
        
        

        self._linegroup_id = None
        self._body = None
        self.discriminator = None

        self.linegroup_id = linegroup_id
        if body is not None:
            self.body = body

    @property
    def linegroup_id(self):
        r"""Gets the linegroup_id of this UpdateLineGroupsRequest.

        **参数解释：** 线路分组ID。 获取方式：通过查询线路分组列表（ListLineGroups）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The linegroup_id of this UpdateLineGroupsRequest.
        :rtype: str
        """
        return self._linegroup_id

    @linegroup_id.setter
    def linegroup_id(self, linegroup_id):
        r"""Sets the linegroup_id of this UpdateLineGroupsRequest.

        **参数解释：** 线路分组ID。 获取方式：通过查询线路分组列表（ListLineGroups）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param linegroup_id: The linegroup_id of this UpdateLineGroupsRequest.
        :type linegroup_id: str
        """
        self._linegroup_id = linegroup_id

    @property
    def body(self):
        r"""Gets the body of this UpdateLineGroupsRequest.

        :return: The body of this UpdateLineGroupsRequest.
        :rtype: :class:`huaweicloudsdkdns.v2.UpdateLineGroupsRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateLineGroupsRequest.

        :param body: The body of this UpdateLineGroupsRequest.
        :type body: :class:`huaweicloudsdkdns.v2.UpdateLineGroupsRequestBody`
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
        if not isinstance(other, UpdateLineGroupsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
