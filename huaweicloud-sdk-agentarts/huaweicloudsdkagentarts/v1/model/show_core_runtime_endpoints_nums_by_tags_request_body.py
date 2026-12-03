# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreRuntimeEndpointsNumsByTagsRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'without_any_tag': 'bool',
        'tags': 'list[CoreRunTagValuesForTMS]',
        'matches': 'list[CoreRunTagForTMS]'
    }

    attribute_map = {
        'without_any_tag': 'without_any_tag',
        'tags': 'tags',
        'matches': 'matches'
    }

    def __init__(self, without_any_tag=None, tags=None, matches=None):
        r"""ShowCoreRuntimeEndpointsNumsByTagsRequestBody

        The model defined in huaweicloud sdk

        :param without_any_tag: 是否查询所有不带标签的资源，默认false。
        :type without_any_tag: bool
        :param tags: 包含的标签列表，key之间是与的关系，value是或的关系。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagValuesForTMS`]
        :param matches: 搜索字段，key只支持resource_name。
        :type matches: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagForTMS`]
        """
        
        

        self._without_any_tag = None
        self._tags = None
        self._matches = None
        self.discriminator = None

        if without_any_tag is not None:
            self.without_any_tag = without_any_tag
        if tags is not None:
            self.tags = tags
        if matches is not None:
            self.matches = matches

    @property
    def without_any_tag(self):
        r"""Gets the without_any_tag of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.

        是否查询所有不带标签的资源，默认false。

        :return: The without_any_tag of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.
        :rtype: bool
        """
        return self._without_any_tag

    @without_any_tag.setter
    def without_any_tag(self, without_any_tag):
        r"""Sets the without_any_tag of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.

        是否查询所有不带标签的资源，默认false。

        :param without_any_tag: The without_any_tag of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.
        :type without_any_tag: bool
        """
        self._without_any_tag = without_any_tag

    @property
    def tags(self):
        r"""Gets the tags of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.

        包含的标签列表，key之间是与的关系，value是或的关系。

        :return: The tags of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagValuesForTMS`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.

        包含的标签列表，key之间是与的关系，value是或的关系。

        :param tags: The tags of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagValuesForTMS`]
        """
        self._tags = tags

    @property
    def matches(self):
        r"""Gets the matches of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.

        搜索字段，key只支持resource_name。

        :return: The matches of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagForTMS`]
        """
        return self._matches

    @matches.setter
    def matches(self, matches):
        r"""Sets the matches of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.

        搜索字段，key只支持resource_name。

        :param matches: The matches of this ShowCoreRuntimeEndpointsNumsByTagsRequestBody.
        :type matches: list[:class:`huaweicloudsdkagentarts.v1.CoreRunTagForTMS`]
        """
        self._matches = matches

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
        if not isinstance(other, ShowCoreRuntimeEndpointsNumsByTagsRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
