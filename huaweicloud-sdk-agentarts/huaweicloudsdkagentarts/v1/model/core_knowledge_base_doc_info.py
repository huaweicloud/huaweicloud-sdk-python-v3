# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseDocInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'name': 'str',
        'add_type': 'str',
        'doc_type': 'str',
        'status': 'str',
        'failure_reason': 'str',
        'doc_size': 'int',
        'doc_summary': 'str',
        'obs_path': 'str',
        'created_at': 'str',
        'updated_at': 'str'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'add_type': 'add_type',
        'doc_type': 'doc_type',
        'status': 'status',
        'failure_reason': 'failure_reason',
        'doc_size': 'doc_size',
        'doc_summary': 'doc_summary',
        'obs_path': 'obs_path',
        'created_at': 'created_at',
        'updated_at': 'updated_at'
    }

    def __init__(self, id=None, name=None, add_type=None, doc_type=None, status=None, failure_reason=None, doc_size=None, doc_summary=None, obs_path=None, created_at=None, updated_at=None):
        r"""CoreKnowledgeBaseDocInfo

        The model defined in huaweicloud sdk

        :param id: 文档ID，最小长度：0，最大长度：64
        :type id: str
        :param name: 文档名称，最小长度：0，最大长度：256
        :type name: str
        :param add_type: 导入方式，LOCAL-本地上传，OBS-OBS导入。（LOCAL：本地上传；OBS：OBS导入）
        :type add_type: str
        :param doc_type: 文档格式。枚举：txt/md/html/csv/doc/docx/xls/xlsx/pdf/ppt/pptx/jpg/jpeg/png
        :type doc_type: str
        :param status: 文档处理状态。（COMPLETED：处理完成；FAILED：处理失败；QUEUED：排队中；DELETING：删除中；PROCESSING：处理中；UPDATE_FAILED：更新失败）
        :type status: str
        :param failure_reason: 文档处理失败时的原因，最小长度：0，最大长度：2048
        :type failure_reason: str
        :param doc_size: 文档大小，单位为字节（Byte），最小值：0，最大值：99999999
        :type doc_size: int
        :param doc_summary: 文档摘要，最小长度：0，最大长度：1024
        :type doc_summary: str
        :param obs_path: OBS文档路径，仅当导入方式为OBS时返回，最小长度：0，最大长度：1024
        :type obs_path: str
        :param created_at: 文档创建时间，ISO 8601格式。
        :type created_at: str
        :param updated_at: 文档最后更新时间，ISO 8601格式。
        :type updated_at: str
        """
        
        

        self._id = None
        self._name = None
        self._add_type = None
        self._doc_type = None
        self._status = None
        self._failure_reason = None
        self._doc_size = None
        self._doc_summary = None
        self._obs_path = None
        self._created_at = None
        self._updated_at = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if add_type is not None:
            self.add_type = add_type
        if doc_type is not None:
            self.doc_type = doc_type
        if status is not None:
            self.status = status
        if failure_reason is not None:
            self.failure_reason = failure_reason
        if doc_size is not None:
            self.doc_size = doc_size
        if doc_summary is not None:
            self.doc_summary = doc_summary
        if obs_path is not None:
            self.obs_path = obs_path
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at

    @property
    def id(self):
        r"""Gets the id of this CoreKnowledgeBaseDocInfo.

        文档ID，最小长度：0，最大长度：64

        :return: The id of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this CoreKnowledgeBaseDocInfo.

        文档ID，最小长度：0，最大长度：64

        :param id: The id of this CoreKnowledgeBaseDocInfo.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this CoreKnowledgeBaseDocInfo.

        文档名称，最小长度：0，最大长度：256

        :return: The name of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CoreKnowledgeBaseDocInfo.

        文档名称，最小长度：0，最大长度：256

        :param name: The name of this CoreKnowledgeBaseDocInfo.
        :type name: str
        """
        self._name = name

    @property
    def add_type(self):
        r"""Gets the add_type of this CoreKnowledgeBaseDocInfo.

        导入方式，LOCAL-本地上传，OBS-OBS导入。（LOCAL：本地上传；OBS：OBS导入）

        :return: The add_type of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._add_type

    @add_type.setter
    def add_type(self, add_type):
        r"""Sets the add_type of this CoreKnowledgeBaseDocInfo.

        导入方式，LOCAL-本地上传，OBS-OBS导入。（LOCAL：本地上传；OBS：OBS导入）

        :param add_type: The add_type of this CoreKnowledgeBaseDocInfo.
        :type add_type: str
        """
        self._add_type = add_type

    @property
    def doc_type(self):
        r"""Gets the doc_type of this CoreKnowledgeBaseDocInfo.

        文档格式。枚举：txt/md/html/csv/doc/docx/xls/xlsx/pdf/ppt/pptx/jpg/jpeg/png

        :return: The doc_type of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._doc_type

    @doc_type.setter
    def doc_type(self, doc_type):
        r"""Sets the doc_type of this CoreKnowledgeBaseDocInfo.

        文档格式。枚举：txt/md/html/csv/doc/docx/xls/xlsx/pdf/ppt/pptx/jpg/jpeg/png

        :param doc_type: The doc_type of this CoreKnowledgeBaseDocInfo.
        :type doc_type: str
        """
        self._doc_type = doc_type

    @property
    def status(self):
        r"""Gets the status of this CoreKnowledgeBaseDocInfo.

        文档处理状态。（COMPLETED：处理完成；FAILED：处理失败；QUEUED：排队中；DELETING：删除中；PROCESSING：处理中；UPDATE_FAILED：更新失败）

        :return: The status of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this CoreKnowledgeBaseDocInfo.

        文档处理状态。（COMPLETED：处理完成；FAILED：处理失败；QUEUED：排队中；DELETING：删除中；PROCESSING：处理中；UPDATE_FAILED：更新失败）

        :param status: The status of this CoreKnowledgeBaseDocInfo.
        :type status: str
        """
        self._status = status

    @property
    def failure_reason(self):
        r"""Gets the failure_reason of this CoreKnowledgeBaseDocInfo.

        文档处理失败时的原因，最小长度：0，最大长度：2048

        :return: The failure_reason of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._failure_reason

    @failure_reason.setter
    def failure_reason(self, failure_reason):
        r"""Sets the failure_reason of this CoreKnowledgeBaseDocInfo.

        文档处理失败时的原因，最小长度：0，最大长度：2048

        :param failure_reason: The failure_reason of this CoreKnowledgeBaseDocInfo.
        :type failure_reason: str
        """
        self._failure_reason = failure_reason

    @property
    def doc_size(self):
        r"""Gets the doc_size of this CoreKnowledgeBaseDocInfo.

        文档大小，单位为字节（Byte），最小值：0，最大值：99999999

        :return: The doc_size of this CoreKnowledgeBaseDocInfo.
        :rtype: int
        """
        return self._doc_size

    @doc_size.setter
    def doc_size(self, doc_size):
        r"""Sets the doc_size of this CoreKnowledgeBaseDocInfo.

        文档大小，单位为字节（Byte），最小值：0，最大值：99999999

        :param doc_size: The doc_size of this CoreKnowledgeBaseDocInfo.
        :type doc_size: int
        """
        self._doc_size = doc_size

    @property
    def doc_summary(self):
        r"""Gets the doc_summary of this CoreKnowledgeBaseDocInfo.

        文档摘要，最小长度：0，最大长度：1024

        :return: The doc_summary of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._doc_summary

    @doc_summary.setter
    def doc_summary(self, doc_summary):
        r"""Sets the doc_summary of this CoreKnowledgeBaseDocInfo.

        文档摘要，最小长度：0，最大长度：1024

        :param doc_summary: The doc_summary of this CoreKnowledgeBaseDocInfo.
        :type doc_summary: str
        """
        self._doc_summary = doc_summary

    @property
    def obs_path(self):
        r"""Gets the obs_path of this CoreKnowledgeBaseDocInfo.

        OBS文档路径，仅当导入方式为OBS时返回，最小长度：0，最大长度：1024

        :return: The obs_path of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._obs_path

    @obs_path.setter
    def obs_path(self, obs_path):
        r"""Sets the obs_path of this CoreKnowledgeBaseDocInfo.

        OBS文档路径，仅当导入方式为OBS时返回，最小长度：0，最大长度：1024

        :param obs_path: The obs_path of this CoreKnowledgeBaseDocInfo.
        :type obs_path: str
        """
        self._obs_path = obs_path

    @property
    def created_at(self):
        r"""Gets the created_at of this CoreKnowledgeBaseDocInfo.

        文档创建时间，ISO 8601格式。

        :return: The created_at of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this CoreKnowledgeBaseDocInfo.

        文档创建时间，ISO 8601格式。

        :param created_at: The created_at of this CoreKnowledgeBaseDocInfo.
        :type created_at: str
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this CoreKnowledgeBaseDocInfo.

        文档最后更新时间，ISO 8601格式。

        :return: The updated_at of this CoreKnowledgeBaseDocInfo.
        :rtype: str
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this CoreKnowledgeBaseDocInfo.

        文档最后更新时间，ISO 8601格式。

        :param updated_at: The updated_at of this CoreKnowledgeBaseDocInfo.
        :type updated_at: str
        """
        self._updated_at = updated_at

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
        if not isinstance(other, CoreKnowledgeBaseDocInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
